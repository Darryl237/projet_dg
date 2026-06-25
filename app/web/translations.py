"""Bilingual (FR/EN) translation dictionary for the Projet DG Streamlit UI."""

from __future__ import annotations

T: dict[str, dict[str, str]] = {
    # ── General ────────────────────────────────────────────────────────────────
    "lang_selector": {
        "fr": "Langue / Language",
        "en": "Langue / Language",
    },
    "app_title": {
        "fr": "Projet DG",
        "en": "Projet DG",
    },
    "app_subtitle": {
        "fr": "Démonstration médicale",
        "en": "Medical demonstration",
    },
    # ── Login ──────────────────────────────────────────────────────────────────
    "login_system_title": {
        "fr": "Système de prédiction du diabète gestationnel",
        "en": "Gestational Diabetes Risk Prediction System",
    },
    "login_platform_subtitle": {
        "fr": "Plateforme de démonstration (thèse de médecine)",
        "en": "Medical thesis demonstration platform",
    },
    "login_disclaimer": {
        "fr": "Démonstration académique uniquement.",
        "en": "For academic demonstration only.",
    },
    "login_username": {
        "fr": "Nom d'utilisateur",
        "en": "Username",
    },
    "login_password": {
        "fr": "Mot de passe",
        "en": "Password",
    },
    "login_button": {
        "fr": "Se connecter",
        "en": "Log in",
    },
    "login_failed": {
        "fr": "Identifiants incorrects. Veuillez réessayer.",
        "en": "Incorrect credentials. Please try again.",
    },
    # ── Navigation ─────────────────────────────────────────────────────────────
    "nav_home": {
        "fr": "Accueil",
        "en": "Home",
    },
    "nav_prediction": {
        "fr": "Prédiction",
        "en": "Prediction",
    },
    "nav_model_info": {
        "fr": "Informations modèle",
        "en": "Model information",
    },
    "nav_demo_guide": {
        "fr": "Guide de démonstration",
        "en": "Demo guide",
    },
    "nav_team": {
        "fr": "Équipe de recherche",
        "en": "Research team",
    },
    # ── Disclaimer ─────────────────────────────────────────────────────────────
    "disclaimer_text": {
        "fr": (
            "<strong>Avis médical :</strong> cet outil est une aide à la décision à titre "
            "indicatif et ne remplace pas un diagnostic médical professionnel."
        ),
        "en": (
            "<strong>Medical notice:</strong> this tool provides decision support for "
            "informational purposes only and does not replace professional medical diagnosis."
        ),
    },
    # ── Home page ──────────────────────────────────────────────────────────────
    "home_title": {
        "fr": "Tableau de bord clinique",
        "en": "Clinical dashboard",
    },
    "home_subtitle": {
        "fr": (
            "Interface de démonstration pour présenter le workflow de prédiction du "
            "risque de diabète gestationnel au premier trimestre."
        ),
        "en": (
            "Demonstration interface for presenting the gestational diabetes risk "
            "prediction workflow at the first trimester."
        ),
    },
    "home_card1_title": {
        "fr": "Objectif",
        "en": "Objective",
    },
    "home_card1_body": {
        "fr": (
            "Estimer le risque de diabète gestationnel au premier trimestre à partir "
            "de variables cliniques et sociodémographiques, sans recours aux variables biologiques."
        ),
        "en": (
            "Estimate gestational diabetes risk at the first trimester from clinical and "
            "sociodemographic variables, without biological markers."
        ),
    },
    "home_card1_badge": {
        "fr": "Prototype",
        "en": "Prototype",
    },
    "home_card2_title": {
        "fr": "Contexte clinique",
        "en": "Clinical context",
    },
    "home_card2_body": {
        "fr": (
            "Le diabète gestationnel touche environ 10 à 25 % des grossesses selon les "
            "populations. Un dépistage précoce permet de réduire les complications maternelles et fœtales."
        ),
        "en": (
            "Gestational diabetes affects approximately 10–25% of pregnancies depending on the "
            "population. Early screening reduces maternal and foetal complications."
        ),
    },
    "home_card2_badge": {
        "fr": "Santé publique",
        "en": "Public health",
    },
    "home_card3_title": {
        "fr": "Modèle",
        "en": "Model",
    },
    "home_card3_body": {
        "fr": (
            "Régression logistique avec calibration isotonique, entraînée sur 30 000 "
            "observations simulées. Les artefacts existants sont utilisés sans modification."
        ),
        "en": (
            "Logistic regression with isotonic calibration, trained on 30,000 simulated "
            "observations. Existing artefacts are used without modification."
        ),
    },
    "home_card3_badge": {
        "fr": "ML existant",
        "en": "Existing ML",
    },
    "home_card4_title": {
        "fr": "Démonstration",
        "en": "Demonstration",
    },
    "home_card4_body": {
        "fr": (
            "L'interface permet de saisir les 18 variables attendues et d'afficher le "
            "risque estimé avec interprétation clinique."
        ),
        "en": (
            "The interface allows entering all 18 required variables and displays the "
            "estimated risk with clinical interpretation."
        ),
    },
    "home_card4_badge": {
        "fr": "Soutenance",
        "en": "Thesis defence",
    },
    "home_how_title": {
        "fr": "Comment tester la démonstration",
        "en": "How to test the demonstration",
    },
    "home_steps": {
        "fr": (
            "1. Ouvrez **Prédiction** et saisissez les informations de la patiente.\n"
            "2. Consultez le **résultat** affiché avec la probabilité et le niveau de risque.\n"
            "3. Terminez avec **Informations modèle** pour présenter les performances."
        ),
        "en": (
            "1. Open **Prediction** and enter the patient's information.\n"
            "2. Review the **result** showing the probability and risk level.\n"
            "3. Finish with **Model information** to present the performance."
        ),
    },
    # ── Prediction page ────────────────────────────────────────────────────────
    "prediction_title": {
        "fr": "Prédiction du risque",
        "en": "Risk prediction",
    },
    "prediction_subtitle": {
        "fr": "Saisir les informations de la patiente et lancer le modèle existant.",
        "en": "Enter patient information and run the existing model.",
    },
    "step1_title": {
        "fr": "Étape 1 — Profil patient",
        "en": "Step 1 — Patient profile",
    },
    "step2_title": {
        "fr": "Étape 2 — Mesures cliniques",
        "en": "Step 2 — Clinical measurements",
    },
    "step3_title": {
        "fr": "Étape 3 — Antécédents et facteurs de risque",
        "en": "Step 3 — Medical history and risk factors",
    },
    "predict_button": {
        "fr": "Lancer la prédiction",
        "en": "Run prediction",
    },
    "prediction_values_expander": {
        "fr": "Voir les valeurs utilisées",
        "en": "Show input values",
    },
    # ── Feature labels ─────────────────────────────────────────────────────────
    "lbl_age_maternel": {
        "fr": "Âge maternel",
        "en": "Maternal age",
    },
    "lbl_parite": {
        "fr": "Parité",
        "en": "Parity",
    },
    "lbl_niveau_etude": {
        "fr": "Niveau d'étude",
        "en": "Education level",
    },
    "lbl_zone_residence": {
        "fr": "Zone de résidence",
        "en": "Residence area",
    },
    "lbl_imc": {
        "fr": "IMC (kg/m²)",
        "en": "BMI (kg/m²)",
    },
    "lbl_ta_systolique": {
        "fr": "Tension artérielle systolique (mmHg)",
        "en": "Systolic blood pressure (mmHg)",
    },
    "lbl_ta_diastolique": {
        "fr": "Tension artérielle diastolique (mmHg)",
        "en": "Diastolic blood pressure (mmHg)",
    },
    "lbl_hta_chronique": {
        "fr": "Hypertension artérielle chronique",
        "en": "Chronic arterial hypertension",
    },
    "lbl_sedentarite": {
        "fr": "Sédentarité",
        "en": "Sedentary lifestyle",
    },
    "lbl_tabagisme": {
        "fr": "Tabagisme",
        "en": "Smoking",
    },
    "lbl_alcoolisme": {
        "fr": "Alcoolisme",
        "en": "Alcohol use",
    },
    "lbl_atcd_gdm": {
        "fr": "Antécédent de diabète gestationnel",
        "en": "History of gestational diabetes",
    },
    "lbl_atcd_macrosomie": {
        "fr": "Antécédent de macrosomie",
        "en": "History of macrosomia",
    },
    "lbl_atcd_preeclampsie": {
        "fr": "Antécédent de prééclampsie",
        "en": "History of pre-eclampsia",
    },
    "lbl_atcd_familial_diabete_1er_deg": {
        "fr": "Antécédent familial de diabète au 1er degré",
        "en": "Family history of diabetes (1st degree)",
    },
    "lbl_sopk": {
        "fr": "SOPK (Syndrome des ovaires polykystiques)",
        "en": "PCOS (Polycystic ovary syndrome)",
    },
    "lbl_grossesse_multiple": {
        "fr": "Grossesse multiple",
        "en": "Multiple pregnancy",
    },
    "lbl_sa_premiere_consult": {
        "fr": "SA à la première consultation",
        "en": "Gestational week at first visit",
    },
    # ── Categorical option display labels (values sent to model are always FR) ─
    "opt_nullipare": {"fr": "Nullipare", "en": "Nulliparous"},
    "opt_primipare": {"fr": "Primipare", "en": "Primiparous"},
    "opt_multipare": {"fr": "Multipare", "en": "Multiparous"},
    "opt_aucun": {"fr": "Aucun", "en": "None"},
    "opt_primaire": {"fr": "Primaire", "en": "Primary"},
    "opt_secondaire": {"fr": "Secondaire", "en": "Secondary"},
    "opt_superieur": {"fr": "Superieur", "en": "Higher"},
    "opt_urbain": {"fr": "Urbain", "en": "Urban"},
    "opt_rural": {"fr": "Rural", "en": "Rural"},
    "opt_oui": {"fr": "Oui", "en": "Yes"},
    "opt_non": {"fr": "Non", "en": "No"},
    # ── Result section ─────────────────────────────────────────────────────────
    "result_title": {
        "fr": "Résultat de la prédiction",
        "en": "Prediction result",
    },
    "result_model_used": {
        "fr": "Modèle utilisé",
        "en": "Model used",
    },
    "result_probability": {
        "fr": "Probabilité estimée",
        "en": "Estimated probability",
    },
    "result_threshold": {
        "fr": "Seuil de décision",
        "en": "Decision threshold",
    },
    "result_high_risk": {
        "fr": "Risque élevé",
        "en": "High risk",
    },
    "result_low_risk": {
        "fr": "Risque faible",
        "en": "Low risk",
    },
    "result_high_interp": {
        "fr": (
            "Le résultat dépasse le seuil retenu. Une orientation vers un dépistage "
            "ou un avis clinique est recommandée selon le protocole prévu."
        ),
        "en": (
            "The result exceeds the decision threshold. Referral for screening or "
            "clinical assessment is recommended per the applicable protocol."
        ),
    },
    "result_low_interp": {
        "fr": (
            "Le résultat ne dépasse pas le seuil de risque retenu pour cette démonstration. "
            "Une surveillance de routine reste conseillée."
        ),
        "en": (
            "The result does not exceed the risk threshold for this demonstration. "
            "Routine monitoring remains advisable."
        ),
    },
    "result_not_diagnosis": {
        "fr": "Ce résultat est indicatif et ne constitue pas un diagnostic médical.",
        "en": "This result is informational and does not constitute a medical diagnosis.",
    },
    "result_last": {
        "fr": "Dernier résultat",
        "en": "Latest result",
    },
    # ── Model info page ────────────────────────────────────────────────────────
    "model_title": {
        "fr": "Informations sur le modèle",
        "en": "Model information",
    },
    "model_subtitle": {
        "fr": "Résumé des artefacts et performances disponibles dans le projet.",
        "en": "Summary of project artefacts and available performance metrics.",
    },
    "model_project_card": {
        "fr": "Projet",
        "en": "Project",
    },
    "model_selected_card": {
        "fr": "Modèle sélectionné",
        "en": "Selected model",
    },
    "model_perf_title": {
        "fr": "Mesures de performance (seuil 0.06)",
        "en": "Performance metrics (threshold 0.06)",
    },
    "model_confusion_title": {
        "fr": "Matrice de confusion",
        "en": "Confusion matrix",
    },
    "model_candidates_title": {
        "fr": "Modèles candidats comparés",
        "en": "Compared candidate models",
    },
    "model_external_title": {
        "fr": "Validation externe",
        "en": "External validation",
    },
    "model_no_metrics": {
        "fr": "Le fichier de métriques est introuvable.",
        "en": "Metrics file not found.",
    },
    "model_no_confusion": {
        "fr": "La matrice de confusion n'est pas disponible.",
        "en": "Confusion matrix image is not available.",
    },
    # ── Demo guide page ────────────────────────────────────────────────────────
    "guide_title": {
        "fr": "Guide de démonstration",
        "en": "Demo guide",
    },
    "guide_subtitle": {
        "fr": "Parcours recommandé pour présenter l'application en cinq à sept minutes.",
        "en": "Recommended walkthrough for presenting the application in five to seven minutes.",
    },
    "guide_step1": {
        "fr": ("Connexion", "Connectez-vous avec le compte de démonstration, puis présentez le tableau de bord."),
        "en": ("Login", "Sign in with the demo account, then introduce the dashboard."),
    },
    "guide_step2": {
        "fr": ("Ouvrir Prédiction", "Accédez au formulaire depuis la barre latérale."),
        "en": ("Open Prediction", "Access the form from the sidebar."),
    },
    "guide_step3": {
        "fr": ("Saisir les valeurs", "Utilisez un cas ci-contre et conservez les autres valeurs par défaut."),
        "en": ("Enter values", "Use one of the sample cases and keep the other default values."),
    },
    "guide_step4": {
        "fr": ("Lancer la prédiction", "Cliquez sur le bouton pour interroger le modèle existant."),
        "en": ("Run prediction", "Click the button to query the existing model."),
    },
    "guide_step5": {
        "fr": ("Examiner le résultat", "Montrez la probabilité estimée, le seuil et l'interprétation."),
        "en": ("Review the result", "Show the estimated probability, threshold and interpretation."),
    },
    "guide_step6": {
        "fr": ("Informations modèle", "Présentez les métriques de performance et la matrice de confusion."),
        "en": ("Model information", "Present performance metrics and the confusion matrix."),
    },
    "guide_access_title": {
        "fr": "Accès démo",
        "en": "Demo access",
    },
    "guide_credentials": {
        "fr": "**Utilisateur :** `admin`  \n**Mot de passe :** `daikii123`",
        "en": "**Username:** `admin`  \n**Password:** `daikii123`",
    },
    "guide_talking_title": {
        "fr": "Points à présenter",
        "en": "Talking points",
    },
    "guide_talking": {
        "fr": (
            "Expliquez l'objectif académique, les 18 variables cliniques utilisées, "
            "le seuil de décision (0.06) optimisé pour la sensibilité, et les "
            "limites médicales de l'outil."
        ),
        "en": (
            "Explain the academic objective, the 18 clinical variables used, "
            "the decision threshold (0.06) optimised for sensitivity, and the "
            "medical limitations of the tool."
        ),
    },
    "guide_samples_title": {
        "fr": "Cas d'essai",
        "en": "Sample cases",
    },
    "guide_sample_high": {
        "fr": ("Risque élevé", "Âge 38 · IMC 32 · ATCD diabète gestationnel : Oui · ATCD familial : Oui"),
        "en": ("High risk", "Age 38 · BMI 32 · History of gestational diabetes: Yes · Family history: Yes"),
    },
    "guide_sample_low": {
        "fr": ("Risque faible", "Âge 25 · IMC 22 · Valeurs cliniques normales · Aucun antécédent"),
        "en": ("Low risk", "Age 25 · BMI 22 · Normal clinical values · No medical history"),
    },
    # ── Team page ──────────────────────────────────────────────────────────────
    "team_title": {
        "fr": "Équipe de recherche",
        "en": "Research team",
    },
    "team_subtitle": {
        "fr": "Informations de présentation pour le projet de thèse.",
        "en": "Presentation information for the thesis project.",
    },
    "team_students_label": {
        "fr": "Étudiants",
        "en": "Students",
    },
    "team_students_value": {
        "fr": "David Ben Zaza, Darryl Momo",
        "en": "David Ben Zaza, Darryl Momo",
    },
    "team_supervisors_label": {
        "fr": "Encadrants",
        "en": "Supervisors",
    },
    "team_supervisors_value": {
        "fr": "Pr Mve et Pr Bediang",
        "en": "Pr Mve and Pr Bediang",
    },
    "team_institution_label": {
        "fr": "Institution",
        "en": "Institution",
    },
    "team_institution_value": {
        "fr": "CHUY et HGOPY",
        "en": "CHUY and HGOPY",
    },
    "team_dept_label": {
        "fr": "Département",
        "en": "Department",
    },
    "team_dept_value": {
        "fr": "Gynécologie-obstétrique",
        "en": "Obstetrics and Gynecology",
    },
    "team_project_label": {
        "fr": "Projet",
        "en": "Project",
    },
    "team_project_value": {
        "fr": "Prédiction du risque de diabète gestationnel au premier trimestre",
        "en": "Gestational diabetes risk prediction at the first trimester",
    },
    "team_compliance": {
        "fr": (
            "Cette application est un prototype de recherche. Elle ne constitue pas un "
            "dispositif médical validé et ne doit pas être utilisée pour des décisions "
            "cliniques autonomes sans validation médicale, éthique et réglementaire appropriée."
        ),
        "en": (
            "This application is a research prototype. It is not a validated medical device "
            "and must not be used for autonomous clinical decisions without appropriate "
            "medical, ethical and regulatory validation."
        ),
    },
}


def t(key: str, lang: str) -> str:
    """Return the translation for *key* in *lang* ('fr' or 'en')."""
    entry = T.get(key, {})
    return entry.get(lang, entry.get("fr", f"[{key}]"))
