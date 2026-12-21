import streamlit as st
import pandas as pd
import joblib

# ---------------------------------------------------------
# 1. PAGE CONFIG & CUSTOM HEALTHCARE CSS (LIGHT & DARK SAFE)
# ---------------------------------------------------------
st.set_page_config(
    page_title="CardioGuard AI | Heart Risk Assessment",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Force clean typography & readable dark ink across light/dark themes */
    html, body, .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #293244 !important;
    }

    /* Soft Rose-Ivory Clinical Background */
    .stApp {
        background: radial-gradient(circle at 12% 18%, #F8E1E7 0%, transparent 42%),
                    radial-gradient(circle at 88% 12%, #EEE8F5 0%, transparent 45%),
                    linear-gradient(135deg, #FFF8F7 0%, #FDF0F1 50%, #F5F0F7 100%) !important;
    }

    /* Top Streamlit header bar blending */
    header[data-testid="stHeader"] {
        background: rgba(255, 248, 247, 0.82) !important;
        backdrop-filter: blur(8px);
    }

    .block-container {
        padding-top: 2.2rem;
        padding-bottom: 2.5rem;
        max-width: 1200px;
    }

    /* Cardiovascular Care Hero Header */
    .hero-card {
        background: linear-gradient(125deg, #71364D 0%, #93465F 55%, #B65D75 100%);
        border-radius: 20px;
        padding: 26px 32px;
        color: #FFFFFF !important;
        box-shadow: 0 14px 32px rgba(113, 54, 77, 0.18);
        margin-bottom: 22px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 16px;
    }

    .hero-title {
        font-size: 1.85rem;
        font-weight: 800;
        margin: 0;
        color: #FFFFFF !important;
        letter-spacing: -0.02em;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .hero-subtitle {
        font-size: 0.96rem;
        color: #FBE8ED !important;
        margin-top: 6px;
        margin-bottom: 0;
        font-weight: 400;
    }

    .pulse-heart {
        display: inline-block;
        font-size: 2rem;
        animation: heartbeat 1.4s infinite ease-in-out;
    }

    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        15% { transform: scale(1.22); }
        30% { transform: scale(1); }
        45% { transform: scale(1.15); }
        60% { transform: scale(1); }
    }

    .badge-pill {
        background: rgba(255, 255, 255, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.32);
        padding: 8px 16px;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 600;
        color: #FFFFFF !important;
        text-align: center;
    }

    /* Style Streamlit Form & Columns with soft clinical surfaces */
    div[data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid rgba(147, 70, 95, 0.16);
        border-radius: 22px;
        padding: 24px 26px;
        box-shadow: 0 10px 28px rgba(15, 41, 51, 0.06);
    }

    .section-header {
        font-size: 1.06rem;
        font-weight: 800;
        color: #71364D !important;
        margin-bottom: 14px;
        padding-bottom: 8px;
        border-bottom: 2px solid #F0D9E0;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* CRITICAL FIX: Make ALL Widget Labels clearly visible in Dark Slate */
    label, .stSlider label p, .stSelectbox label p, .stNumberInput label p,
    div[data-testid="stWidgetLabel"] p {
        color: #293244 !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
    }

    /* Slider min/max tick numbers visibility */
    div[data-testid="stSliderTickBarMin"],
    div[data-testid="stSliderTickBarMax"] {
        color: #6A5863 !important;
        font-weight: 600 !important;
    }

    /* Clean white input boxes with dark readable text */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    input[type="number"] {
        background-color: #FFFFFF !important;
        color: #293244 !important;
        border-color: #E5C7D0 !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }

    div[data-baseweb="select"] span {
        color: #293244 !important;
    }

    /* Number input +/- buttons */
    button[data-testid="stNumberInputStepDown"],
    button[data-testid="stNumberInputStepUp"] {
        background-color: #F9E9ED !important;
        color: #71364D !important;
        border-color: #E5C7D0 !important;
    }

    /* Submit Button Styling */
    div[data-testid="stFormSubmitButton"] > button {
        width: 100%;
        background: linear-gradient(135deg, #C44762 0%, #A93652 100%) !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 1.02rem !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.4rem !important;
        box-shadow: 0 8px 20px rgba(196, 71, 98, 0.24);
        transition: all 0.2s ease;
    }

    div[data-testid="stFormSubmitButton"] > button p {
        color: #FFFFFF !important;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        background: linear-gradient(135deg, #B33B59 0%, #922D49 100%) !important;
        transform: translateY(-1px);
    }

    /* Result Cards */
    .result-high {
        background: linear-gradient(135deg, #FFF1F2 0%, #FFE4E6 100%);
        border: 1.5px solid #FDA4AF;
        border-left: 7px solid #E11D48;
        border-radius: 16px;
        padding: 22px;
        color: #881337 !important;
    }

    .result-high h3, .result-high p, .result-high div {
        color: #881337 !important;
    }

    .result-low {
        background: linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%);
        border: 1.5px solid #6EE7B7;
        border-left: 7px solid #059669;
        border-radius: 16px;
        padding: 22px;
        color: #064E3B !important;
    }

    .result-low h3, .result-low p, .result-low div {
        color: #064E3B !important;
    }

    .metric-mini {
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid #EEDDE3;
        border-radius: 12px;
        padding: 12px 14px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(15, 41, 51, 0.04);
    }

    .metric-label {
        font-size: 0.76rem;
        color: #76616B !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    .metric-val {
        font-size: 1.15rem;
        font-weight: 800;
        color: #293244 !important;
        margin-top: 2px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# 2. LOAD SAVED MODEL & PREPROCESSING ARTIFACTS
# ---------------------------------------------------------
@st.cache_resource
def load_artifacts():
    model = joblib.load("KNN_heart.pkl")
    scaler = joblib.load("scaler.pkl")
    columns = joblib.load("columns.pkl")
    means = joblib.load("imputation_means.pkl")
    return model, scaler, columns, means


try:
    model, scaler, feature_columns, means = load_artifacts()
except FileNotFoundError as e:
    st.error(
        f"Missing artifact file: `{e.filename}`. Make sure `KNN_heart.pkl`, `scaler.pkl`, "
        "`columns.pkl`, and `imputation_means.pkl` are in the same folder as `app.py`."
    )
    st.stop()


# ---------------------------------------------------------
# 3. HERO HEADER
# ---------------------------------------------------------
st.markdown(
    """
    <div class="hero-card">
        <div>
            <div class="hero-title">
                <span class="pulse-heart">🫀</span>
                <span>CardioGuard AI — Clinical Heart Risk Screening</span>
            </div>
            <p class="hero-subtitle">
                Predictive cardiovascular risk evaluation powered by K-Nearest Neighbors (KNN) & standardized clinical biomarkers
            </p>
        </div>
        <div>
            <div class="badge-pill">🩺 Model: KNN Classifier (88.6% Acc | 0.90 F1)</div>
            <div class="badge-pill" style="margin-top: 8px;">
                👨‍💻 Built by Mahesh Thakare • ML Practice Project
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# 4. HUMAN-READABLE CLINICAL OPTION MAPPINGS
# ---------------------------------------------------------
SEX_MAP = {"Male (M)": "M", "Female (F)": "F"}
CHEST_PAIN_MAP = {
    "ASY — Asymptomatic (No chest pain)": "ASY",
    "NAP — Non-Anginal Pain": "NAP",
    "ATA — Atypical Angina": "ATA",
    "TA — Typical Angina": "TA",
}
FASTING_BS_MAP = {
    "Normal (≤ 120 mg/dl)": 0,
    "Elevated (> 120 mg/dl)": 1,
}
RESTING_ECG_MAP = {
    "Normal — Normal Resting ECG": "Normal",
    "ST — ST-T Wave Abnormality": "ST",
    "LVH — Left Ventricular Hypertrophy": "LVH",
}
EXERCISE_ANGINA_MAP = {
    "No (N) — No exercise-induced pain": "N",
    "Yes (Y) — Chest pain during exercise": "Y",
}
ST_SLOPE_MAP = {
    "Up — Upsloping ST Segment": "Up",
    "Flat — Flat ST Segment": "Flat",
    "Down — Downsloping ST Segment": "Down",
}


# ---------------------------------------------------------
# 5. FLEXIBLE 3-GROUP CLINICAL INTAKE FORM
# ---------------------------------------------------------
with st.form("clinical_assessment_form"):
    col1, col2, col3 = st.columns(3, gap="large")

    # Group 1: Patient Demographics & Symptoms
    with col1:
        st.markdown('<div class="section-header">👤 Patient Profile & Symptoms</div>', unsafe_allow_html=True)
        age = st.slider("Age (Years)", min_value=20, max_value=95, value=54, help="Patient age in completed years")
        sex_label = st.selectbox("Biological Sex", options=list(SEX_MAP.keys()))
        cp_label = st.selectbox("Chest Pain Classification", options=list(CHEST_PAIN_MAP.keys()))
        ex_angina_label = st.selectbox("Exercise-Induced Angina", options=list(EXERCISE_ANGINA_MAP.keys()))

    # Group 2: Resting Vitals & Lab Biomarkers
    with col2:
        st.markdown('<div class="section-header">🩸 Vitals & Lab Biomarkers</div>', unsafe_allow_html=True)
        resting_bp = st.number_input(
            "Resting Blood Pressure (mm Hg)",
            min_value=0,
            max_value=250,
            value=130,
            step=1,
            help="Enter 0 if unrecorded — system will auto-impute using training clinical mean.",
        )
        cholesterol = st.number_input(
            "Serum Cholesterol (mg/dl)",
            min_value=0,
            max_value=700,
            value=225,
            step=1,
            help="Enter 0 if lab value is missing — system will auto-impute using training clinical mean.",
        )
        fasting_bs_label = st.selectbox("Fasting Blood Sugar", options=list(FASTING_BS_MAP.keys()))

    # Group 3: ECG & Exercise Stress Metrics
    with col3:
        st.markdown('<div class="section-header">📈 ECG & Exercise Stress Metrics</div>', unsafe_allow_html=True)
        resting_ecg_label = st.selectbox("Resting Electrocardiogram (ECG)", options=list(RESTING_ECG_MAP.keys()))
        max_hr = st.slider(
            "Max Heart Rate Achieved (bpm)",
            min_value=60,
            max_value=210,
            value=142,
            help="Peak heart rate recorded during exercise stress test",
        )
        oldpeak = st.number_input(
            "Oldpeak (ST Depression)",
            min_value=-3.0,
            max_value=7.0,
            value=0.8,
            step=0.1,
            help="ST depression induced by exercise relative to rest",
        )
        st_slope_label = st.selectbox("Peak Exercise ST Slope", options=list(ST_SLOPE_MAP.keys()))

    st.write("")
    submit_col1, submit_col2, submit_col3 = st.columns([1, 1.4, 1])
    with submit_col2:
        submitted = st.form_submit_button("🫀 Run Cardiovascular Risk Analysis")


# ---------------------------------------------------------
# 6. PREPROCESSING & PREDICTION OUTPUT
# ---------------------------------------------------------
if submitted:
    raw_input = pd.DataFrame([{
        "Age": age,
        "Sex": SEX_MAP[sex_label],
        "ChestPainType": CHEST_PAIN_MAP[cp_label],
        "RestingBP": resting_bp,
        "Cholesterol": cholesterol,
        "FastingBS": FASTING_BS_MAP[fasting_bs_label],
        "RestingECG": RESTING_ECG_MAP[resting_ecg_label],
        "MaxHR": max_hr,
        "ExerciseAngina": EXERCISE_ANGINA_MAP[ex_angina_label],
        "Oldpeak": oldpeak,
        "ST_Slope": ST_SLOPE_MAP[st_slope_label],
    }])

    imputed_notes = []
    if raw_input.loc[0, "RestingBP"] == 0:
        raw_input.loc[0, "RestingBP"] = means["RestingBP"]
        imputed_notes.append(f"RestingBP (`0` → `{means['RestingBP']} mm Hg`)")

    if raw_input.loc[0, "Cholesterol"] == 0:
        raw_input.loc[0, "Cholesterol"] = means["Cholesterol"]
        imputed_notes.append(f"Cholesterol (`0` → `{means['Cholesterol']} mg/dl`)")

    encoded_input = (
        pd.get_dummies(raw_input, drop_first=True)
        .reindex(columns=feature_columns, fill_value=0)
        .astype(int)
    )
    scaled_input = scaler.transform(encoded_input)

    prediction = int(model.predict(scaled_input)[0])
    risk_prob = float(model.predict_proba(scaled_input)[0][1])

    st.markdown("### 📋 Clinical Screening Report")

    res_col1, res_col2 = st.columns([1.45, 1], gap="large")

    with res_col1:
        if prediction == 1:
            st.markdown(
                f"""
                <div class="result-high">
                    <h3 style="margin-top:0; margin-bottom:8px;">⚠️ Elevated Heart Disease Risk Detected (Class 1)</h3>
                    <p style="margin-bottom:10px; font-size:0.96rem;">
                        The clinical biomarker profile aligns closely with cardiovascular risk patterns in the reference cohort.
                        <strong>Recommended Action:</strong> Consult a cardiologist for confirmatory diagnostic testing (ECG, Echo, or Stress Angiography).
                    </p>
                    <div style="font-size:0.94rem; font-weight:800;">
                        Estimated Risk Score: {risk_prob * 100:.1f}%
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="result-low">
                    <h3 style="margin-top:0; margin-bottom:8px;">✅ Low Cardiovascular Risk Pattern (Class 0 — Normal)</h3>
                    <p style="margin-bottom:10px; font-size:0.96rem;">
                        The submitted clinical indicators fall within lower-risk physiological ranges based on the trained model.
                        <strong>Recommended Action:</strong> Maintain routine preventive checkups, balanced nutrition, and regular physical activity.
                    </p>
                    <div style="font-size:0.94rem; font-weight:800;">
                        Estimated Risk Score: {risk_prob * 100:.1f}%
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.write("")
        st.progress(min(max(risk_prob, 0.0), 1.0), text=f"Model Confidence for Positive Risk Class: {risk_prob * 100:.1f}%")

        if imputed_notes:
            st.info("ℹ️ **Auto-Imputation Applied:** Zero placeholder values were replaced with training set means: " + ", ".join(imputed_notes))

    with res_col2:
        st.markdown('<div class="section-header">🩺 Entered Vitals Snapshot</div>', unsafe_allow_html=True)

        m1, m2 = st.columns(2)
        with m1:
            st.markdown(
                f'<div class="metric-mini"><div class="metric-label">Resting BP</div><div class="metric-val">{raw_input.loc[0, "RestingBP"]} mm Hg</div></div>',
                unsafe_allow_html=True,
            )
        with m2:
            st.markdown(
                f'<div class="metric-mini"><div class="metric-label">Cholesterol</div><div class="metric-val">{raw_input.loc[0, "Cholesterol"]} mg/dl</div></div>',
                unsafe_allow_html=True,
            )

        st.write("")
        m3, m4 = st.columns(2)
        with m3:
            st.markdown(
                f'<div class="metric-mini"><div class="metric-label">Max Heart Rate</div><div class="metric-val">{max_hr} bpm</div></div>',
                unsafe_allow_html=True,
            )
        with m4:
            st.markdown(
                f'<div class="metric-mini"><div class="metric-label">ST Oldpeak</div><div class="metric-val">{oldpeak}</div></div>',
                unsafe_allow_html=True,
            )

st.write("")
st.caption(
    "Built by Mahesh Thakare | Applied Machine Learning Practice Project • "
    "Disclaimer: CardioGuard AI is an educational decision-support prototype and does not replace professional medical diagnosis."
)