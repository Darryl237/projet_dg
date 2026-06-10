"""Input preprocessing utilities for web/API inference.

The functions in this module are intentionally framework-agnostic. They accept
Python dictionaries, JSON strings, lists of dictionaries, or pandas DataFrames
and return a model-ready DataFrame with the official feature contract.
"""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


FEATURES = [
    "age_maternel",
    "parite",
    "niveau_etude",
    "zone_residence",
    "imc",
    "ta_systolique",
    "ta_diastolique",
    "hta_chronique",
    "sedentarite",
    "tabagisme",
    "alcoolisme",
    "atcd_gdm",
    "atcd_macrosomie",
    "atcd_preeclampsie",
    "atcd_familial_diabete_1er_deg",
    "sopk",
    "grossesse_multiple",
    "sa_premiere_consult",
]

NUMERIC_FEATURES = [
    "age_maternel",
    "imc",
    "ta_systolique",
    "ta_diastolique",
    "sa_premiere_consult",
]

CATEGORICAL_FEATURES = [feature for feature in FEATURES if feature not in NUMERIC_FEATURES]

DEFAULT_NUMERIC_VALUES = {
    "age_maternel": 30.51739344466059,
    "imc": 25.041649612439198,
    "ta_systolique": 118.12546417232411,
    "ta_diastolique": 71.97223159719809,
    "sa_premiere_consult": 9.520299191787304,
}

DEFAULT_CATEGORICAL_VALUES = {
    "parite": "Nullipare",
    "niveau_etude": "Superieur",
    "zone_residence": "Urbain",
    "hta_chronique": "Non",
    "sedentarite": "Non",
    "tabagisme": "Non",
    "alcoolisme": "Non",
    "atcd_gdm": "Non",
    "atcd_macrosomie": "Non",
    "atcd_preeclampsie": "Non",
    "atcd_familial_diabete_1er_deg": "Non",
    "sopk": "Non",
    "grossesse_multiple": "Non",
}

YES_VALUES = {"oui", "o", "yes", "y", "1", "true", "vrai"}
NO_VALUES = {"non", "n", "no", "0", "false", "faux"}


class InputValidationError(ValueError):
    """Raised when a web/API payload cannot be converted into model features."""


def load_feature_schema(schema_path: str | Path = "artifacts/feature_schema/input_schema.json") -> list[str]:
    """Load the official feature list from `input_schema.json`.

    Args:
        schema_path: Path to the JSON schema produced by the notebooks.

    Returns:
        Ordered list of feature names expected by the model.

    Raises:
        InputValidationError: If the schema file is missing or malformed.
    """

    path = Path(schema_path)
    try:
        with path.open("r", encoding="utf-8") as file:
            schema = json.load(file)
    except FileNotFoundError as exc:
        raise InputValidationError(f"Feature schema not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise InputValidationError(f"Invalid feature schema JSON: {path}") from exc

    features = schema.get("features")
    if not isinstance(features, list) or not all(isinstance(item, str) for item in features):
        raise InputValidationError("Feature schema must contain a string list under key 'features'.")
    return features


def parse_numeric(value: Any, field_name: str = "value") -> float:
    """Convert a user-provided numeric value into a float.

    Args:
        value: Raw value from a JSON payload, form field, or DataFrame cell.
        field_name: Human-readable field name used in error messages.

    Returns:
        Parsed floating-point number, or `numpy.nan` when input is missing.

    Raises:
        InputValidationError: If the value cannot be parsed as a number.
    """

    if value is None or pd.isna(value):
        return float("nan")
    if isinstance(value, (int, float, np.integer, np.floating)):
        return float(value)

    text = str(value).strip().replace(",", ".")
    if not text:
        return float("nan")

    match = re.search(r"-?\d+(?:\.\d+)?", text)
    if not match:
        raise InputValidationError(f"Invalid numeric value for {field_name}: {value!r}")
    return float(match.group(0))


def parse_blood_pressure(value: Any) -> tuple[float, float]:
    """Parse a blood pressure value into systolic and diastolic components.

    Args:
        value: Raw value such as `"120/80"`, `"120-80"`, or `"120 80"`.

    Returns:
        Tuple `(ta_systolique, ta_diastolique)`.

    Raises:
        InputValidationError: If the value cannot be parsed into two numbers.
    """

    if value is None or pd.isna(value):
        return float("nan"), float("nan")

    numbers = re.findall(r"\d+(?:[.,]\d+)?", str(value))
    if len(numbers) < 2:
        raise InputValidationError(f"Invalid blood pressure value: {value!r}")

    systolic = parse_numeric(numbers[0], "ta_systolique")
    diastolic = parse_numeric(numbers[1], "ta_diastolique")
    return systolic, diastolic


def compute_bmi(weight_kg: Any, height_cm: Any) -> float:
    """Compute body mass index from weight and height.

    Args:
        weight_kg: Weight in kilograms.
        height_cm: Height in centimeters.

    Returns:
        BMI as `kg/m^2`.

    Raises:
        InputValidationError: If weight or height is missing, invalid, or implausible.
    """

    weight = parse_numeric(weight_kg, "poids_kg")
    height = parse_numeric(height_cm, "taille_cm")

    if math.isnan(weight) or math.isnan(height):
        raise InputValidationError("Weight and height are required to compute BMI.")
    if weight <= 0:
        raise InputValidationError("Weight must be positive to compute BMI.")
    if height <= 0:
        raise InputValidationError("Height must be positive to compute BMI.")
    if height < 80 or height > 230:
        raise InputValidationError(f"Implausible height in centimeters: {height}")

    return weight / ((height / 100) ** 2)


def normalize_yes_no(value: Any, missing_value: str = "Non_renseigne") -> str:
    """Normalize a binary yes/no input.

    Args:
        value: Raw binary value from the user payload.
        missing_value: Value used when the input is missing or unknown.

    Returns:
        `"Oui"`, `"Non"`, or `missing_value`.
    """

    if value is None or pd.isna(value):
        return missing_value

    normalized = str(value).strip().lower()
    if normalized in YES_VALUES:
        return "Oui"
    if normalized in NO_VALUES:
        return "Non"
    if not normalized:
        return missing_value
    return str(value).strip()


def coerce_to_dataframe(payload: Any) -> pd.DataFrame:
    """Convert supported web/API payloads to a DataFrame.

    Args:
        payload: DataFrame, dictionary, list of dictionaries, or JSON string.

    Returns:
        Pandas DataFrame with one or more rows.

    Raises:
        InputValidationError: If the payload type is unsupported.
    """

    if isinstance(payload, pd.DataFrame):
        return payload.copy()

    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except json.JSONDecodeError as exc:
            raise InputValidationError("JSON payload is not valid.") from exc

    if isinstance(payload, dict):
        return pd.DataFrame([payload])

    if isinstance(payload, list) and all(isinstance(item, dict) for item in payload):
        return pd.DataFrame(payload)

    raise InputValidationError(
        "Payload must be a pandas DataFrame, a dict, a list of dicts, or a JSON string."
    )


def prepare_features(
    payload: Any,
    features: list[str] | None = None,
    strict: bool = False,
) -> pd.DataFrame:
    """Prepare model features from DataFrame or JSON-like input.

    Args:
        payload: Input records as DataFrame, dict, list of dicts, or JSON string.
        features: Ordered model features. Defaults to the official feature list.
        strict: If `True`, missing features raise an error. If `False`, missing
            values are imputed with safe application defaults.

    Returns:
        DataFrame containing exactly the requested features in the expected order.

    Raises:
        InputValidationError: If conversion, parsing, or strict validation fails.
    """

    selected_features = features or FEATURES
    df = coerce_to_dataframe(payload)

    if "pression_arterielle" in df.columns and (
        "ta_systolique" not in df.columns or "ta_diastolique" not in df.columns
    ):
        parsed = df["pression_arterielle"].apply(parse_blood_pressure)
        df["ta_systolique"] = parsed.apply(lambda item: item[0])
        df["ta_diastolique"] = parsed.apply(lambda item: item[1])

    if "imc" not in df.columns and {"poids_kg", "taille_cm"}.issubset(df.columns):
        df["imc"] = df.apply(lambda row: compute_bmi(row["poids_kg"], row["taille_cm"]), axis=1)

    missing_features = [feature for feature in selected_features if feature not in df.columns]
    if missing_features and strict:
        raise InputValidationError(f"Missing required feature(s): {missing_features}")

    for feature in missing_features:
        df[feature] = np.nan

    output = df[selected_features].copy()

    for column in NUMERIC_FEATURES:
        if column in output.columns:
            try:
                output[column] = output[column].apply(lambda value: parse_numeric(value, column))
            except InputValidationError:
                raise
            except Exception as exc:
                raise InputValidationError(f"Could not parse numeric feature {column}.") from exc
            output[column] = output[column].fillna(DEFAULT_NUMERIC_VALUES[column])

    for column in CATEGORICAL_FEATURES:
        if column in output.columns:
            if column in {
                "hta_chronique",
                "sedentarite",
                "tabagisme",
                "alcoolisme",
                "atcd_gdm",
                "atcd_macrosomie",
                "atcd_preeclampsie",
                "atcd_familial_diabete_1er_deg",
                "sopk",
                "grossesse_multiple",
            }:
                output[column] = output[column].apply(normalize_yes_no)
            output[column] = output[column].fillna(DEFAULT_CATEGORICAL_VALUES[column])
            output[column] = output[column].astype(str).replace({"": DEFAULT_CATEGORICAL_VALUES[column]})

    return output


def prediction_to_dataframe(predictions: list[dict[str, Any]]) -> pd.DataFrame:
    """Convert prediction records to a DataFrame for dashboards.

    Args:
        predictions: List returned by `DGPredictor.predict`.

    Returns:
        DataFrame suitable for display or CSV export.
    """

    return pd.DataFrame(predictions)
