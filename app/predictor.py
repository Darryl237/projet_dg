"""Model loading and scoring utilities for Projet DG web applications."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from huggingface_hub import hf_hub_download

from app.preprocessing import FEATURES, InputValidationError, load_feature_schema, prepare_features


MODEL_ALIASES = {
    "lr": "dg_lr_isotonic_bundle.joblib",
    "logistic": "dg_lr_isotonic_bundle.joblib",
    "logistic_regression": "dg_lr_isotonic_bundle.joblib",
    "baseline": "dg_lr_isotonic_bundle.joblib",
    "rf": "rf_isotonic_bundle.joblib",
    "random_forest": "rf_isotonic_bundle.joblib",
    "svm": "svm_isotonic_bundle.joblib",
    "xgb": "xgb_isotonic_bundle.joblib",
    "xgboost": "xgb_isotonic_bundle.joblib",
}

# Hugging Face Hub configuration
HF_REPO_ID = "Darryl237/projet_dg-models"
HF_MODELS_SUBFOLDER = "models"


class PredictionError(RuntimeError):
    """Raised when model loading or prediction fails."""


@dataclass(frozen=True)
class PredictionResult:
    """Structured prediction output for a single patient or row."""

    risk_probability: float
    threshold: float
    predicted_label: str
    predicted_positive: bool
    model_name: str

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable representation of the prediction.

        Returns:
            Dictionary with probability, threshold, label, boolean decision and
            model identifier.
        """

        return {
            "risk_probability": self.risk_probability,
            "threshold": self.threshold,
            "predicted_label": self.predicted_label,
            "predicted_positive": self.predicted_positive,
            "model_name": self.model_name,
        }


class DGPredictor:
    """Reusable scorer for Streamlit, FastAPI or Flask applications."""

    def __init__(
        self,
        model_dir: str | Path = "artifacts/models",
        schema_path: str | Path = "artifacts/feature_schema/input_schema.json",
        default_model: str = "logistic_regression",
        use_hf_hub: bool = True,
    ) -> None:
        """Initialize the predictor.

        Args:
            model_dir: Directory containing `.joblib` model bundles (used if use_hf_hub=False).
            schema_path: Path to `input_schema.json`.
            default_model: Alias or filename used when `predict` has no model.
            use_hf_hub: If True, load models from Hugging Face Hub. Otherwise load from disk.

        Raises:
            PredictionError: If paths cannot be initialized.
        """

        self.model_dir = Path(model_dir)
        self.schema_path = Path(schema_path)
        self.default_model = default_model
        self.use_hf_hub = use_hf_hub
        try:
            self.features = load_feature_schema(self.schema_path)
        except InputValidationError:
            self.features = FEATURES
        self._cache: dict[str, dict[str, Any]] = {}

    def resolve_model_path(self, model: str | Path | None = None) -> Path:
        """Resolve a model alias, filename or path to an existing joblib file.

        Args:
            model: Alias such as `"lr"`, filename, or explicit path.

        Returns:
            Existing model bundle path.

        Raises:
            PredictionError: If the bundle does not exist.
        """

        model_value = str(model or self.default_model)
        filename = MODEL_ALIASES.get(model_value, model_value)
        candidate = Path(filename)
        if not candidate.suffix:
            candidate = Path(MODEL_ALIASES.get(filename, filename))
        if not candidate.is_absolute():
            candidate = self.model_dir / candidate

        if not candidate.exists():
            raise PredictionError(f"Model bundle not found: {candidate}")
        return candidate

    def load_bundle(self, model: str | Path | None = None) -> dict[str, Any]:
        """Load a model bundle with in-memory caching.

        Args:
            model: Alias, filename, or path to a joblib bundle.

        Returns:
            Loaded bundle dictionary.

        Raises:
            PredictionError: If the file cannot be loaded or is malformed.
        """

        model_name = str(model or self.default_model)
        filename = MODEL_ALIASES.get(model_name, model_name)
        cache_key = f"{HF_REPO_ID}:{filename}" if self.use_hf_hub else str(self.resolve_model_path(model))
        
        if cache_key in self._cache:
            return self._cache[cache_key]

        try:
            if self.use_hf_hub:
                # Download from Hugging Face Hub
                model_path = hf_hub_download(
                    repo_id=HF_REPO_ID,
                    filename=filename,
                    subfolder=HF_MODELS_SUBFOLDER,
                )
                bundle = joblib.load(model_path)
            else:
                # Load from local disk
                model_path = self.resolve_model_path(model)
                bundle = joblib.load(model_path)
        except Exception as exc:
            raise PredictionError(f"Unable to load model bundle: {filename}") from exc

        if not isinstance(bundle, dict):
            raise PredictionError(f"Model bundle must be a dictionary: {filename}")

        if "calibrator" not in bundle and "model_pipeline" not in bundle:
            raise PredictionError(f"Model bundle has no supported predictor object: {filename}")

        self._cache[cache_key] = bundle
        return bundle

    def predict_proba(
        self,
        payload: Any,
        model: str | Path | None = None,
        strict: bool = False,
    ) -> np.ndarray:
        """Predict calibrated risk probabilities.

        Args:
            payload: DataFrame, dict, list of dicts, or JSON string.
            model: Model alias, filename, or explicit bundle path.
            strict: If `True`, missing features raise an input error.

        Returns:
            One-dimensional numpy array of calibrated probabilities.

        Raises:
            InputValidationError: If payload preprocessing fails.
            PredictionError: If scoring fails.
        """

        bundle = self.load_bundle(model)
        features = bundle.get("features_keep") or self.features
        frame = prepare_features(payload, features=list(features), strict=strict)

        try:
            probabilities = self._predict_bundle_proba(bundle, frame)
        except Exception as exc:
            raise PredictionError("Model scoring failed.") from exc

        return np.asarray(probabilities, dtype=float)

    def predict(
        self,
        payload: Any,
        model: str | Path | None = None,
        threshold: float | None = None,
        strict: bool = False,
    ) -> list[dict[str, Any]]:
        """Predict risk class and probability for one or many records.

        Args:
            payload: DataFrame, dict, list of dicts, or JSON string.
            model: Model alias, filename, or explicit bundle path.
            threshold: Optional decision threshold. Defaults to bundle threshold.
            strict: If `True`, missing features raise an input error.

        Returns:
            List of JSON-serializable prediction dictionaries.
        """

        bundle = self.load_bundle(model)
        probabilities = self.predict_proba(payload, model=model, strict=strict)
        decision_threshold = float(threshold if threshold is not None else bundle.get("threshold", 0.06))
        model_name = self._model_display_name(model, bundle)

        results = []
        for probability in probabilities:
            predicted_positive = bool(probability >= decision_threshold)
            result = PredictionResult(
                risk_probability=float(probability),
                threshold=decision_threshold,
                predicted_label="Oui" if predicted_positive else "Non",
                predicted_positive=predicted_positive,
                model_name=model_name,
            )
            results.append(result.to_dict())
        return results

    def plot_probabilities(
        self,
        payload: Any,
        model: str | Path | None = None,
        threshold: float | None = None,
        strict: bool = False,
    ) -> plt.Figure:
        """Build a matplotlib histogram of predicted probabilities.

        Args:
            payload: DataFrame, dict, list of dicts, or JSON string.
            model: Model alias, filename, or explicit bundle path.
            threshold: Optional decision threshold to display.
            strict: If `True`, missing features raise an input error.

        Returns:
            Matplotlib Figure object that can be rendered by Streamlit or saved.
        """

        bundle = self.load_bundle(model)
        probabilities = self.predict_proba(payload, model=model, strict=strict)
        decision_threshold = float(threshold if threshold is not None else bundle.get("threshold", 0.06))

        fig, ax = plt.subplots(figsize=(8, 4.5))
        ax.hist(probabilities, bins=20, edgecolor="white")
        ax.axvline(decision_threshold, color="red", linestyle="--", label=f"threshold={decision_threshold}")
        ax.set_xlabel("Predicted DG risk probability")
        ax.set_ylabel("Count")
        ax.set_title("Distribution of predicted probabilities")
        ax.legend()
        fig.tight_layout()
        return fig

    @staticmethod
    def _predict_bundle_proba(bundle: dict[str, Any], frame: pd.DataFrame) -> np.ndarray:
        """Route prediction according to the bundle format.

        Args:
            bundle: Loaded model bundle.
            frame: Prepared feature DataFrame.

        Returns:
            Calibrated probabilities for the positive class.

        Raises:
            PredictionError: If the bundle format is unsupported.
        """

        calibrator = bundle.get("calibrator")
        pipeline = bundle.get("model_pipeline")

        if calibrator is not None and hasattr(calibrator, "predict_proba"):
            return calibrator.predict_proba(frame)[:, 1]

        if pipeline is not None and hasattr(pipeline, "predict_proba"):
            raw_probabilities = pipeline.predict_proba(frame)[:, 1]
            if calibrator is not None and hasattr(calibrator, "predict"):
                return calibrator.predict(raw_probabilities)
            return raw_probabilities

        raise PredictionError("Unsupported model bundle format.")

    def _model_display_name(self, model: str | Path | None, bundle: dict[str, Any]) -> str:
        """Return a stable model display name.

        Args:
            model: Requested model alias or path.
            bundle: Loaded bundle dictionary.

        Returns:
            Human-readable model name.
        """

        if bundle.get("model_name"):
            return str(bundle["model_name"])
        return str(model or self.default_model)
