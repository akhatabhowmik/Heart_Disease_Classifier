import streamlit as st
import requests

API_URL = "http://13.221.164.104:8000/predict"

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Heart Disease Predictor",
    page_icon="❤️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    body { background-color: #f7f9fc; }
    .main { background-color: #f7f9fc; }
    .stButton > button {
        background-color: #e63946;
        color: white;
        border-radius: 8px;
        font-size: 16px;
        font-weight: 600;
        padding: 0.5rem 2rem;
        border: none;
        width: 100%;
    }
    .stButton > button:hover { background-color: #c1121f; }
    .result-box {
        padding: 1.2rem 1.5rem;
        border-radius: 10px;
        font-size: 1.3rem;
        font-weight: 700;
        text-align: center;
        margin-top: 1.2rem;
    }
    .heart-disease  { background-color: #ffe0e0; color: #c1121f; border: 2px solid #e63946; }
    .no-heart-disease { background-color: #d8f3dc; color: #1b4332; border: 2px solid #52b788; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("## ❤️ Heart Disease Prediction")
st.write("Fill in the patient's clinical details below and click **Predict** to get a risk assessment.")
st.divider()

# ── Input form ────────────────────────────────────────────────────────────────
with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=0, max_value=120, value=50, step=1)
        sex = st.selectbox("Sex", options=["male", "female"])
        chest_pain_type = st.selectbox(
            "Chest Pain Type",
            options=["ATA", "NAP", "ASY", "TA"],
            help="ATA: Atypical Angina | NAP: Non-Anginal Pain | ASY: Asymptomatic | TA: Typical Angina",
        )
        resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", min_value=0, max_value=300, value=120, step=1)
        cholesterol = st.number_input("Cholesterol (mg/dl)", min_value=0, max_value=600, value=200, step=1)
        fasting_bs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dl",
            options=[0, 1],
            format_func=lambda x: "Yes (1)" if x == 1 else "No (0)",
        )

    with col2:
        resting_ecg = st.selectbox(
            "Resting ECG",
            options=["Normal", "ST", "LVH"],
            help="Normal | ST: ST-T wave abnormality | LVH: Left Ventricular Hypertrophy",
        )
        max_hr = st.number_input("Max Heart Rate Achieved", min_value=0, max_value=250, value=150, step=1)
        exercise_angina = st.selectbox(
            "Exercise-Induced Angina",
            options=["N", "Y"],
            format_func=lambda x: "Yes" if x == "Y" else "No",
        )
        oldpeak = st.number_input(
            "Oldpeak (ST Depression)", min_value=-10.0, max_value=10.0, value=0.0, step=0.1, format="%.1f"
        )
        slope = st.selectbox(
            "ST Slope",
            options=["Up", "Flat", "Down"],
            help="Slope of the peak exercise ST segment",
        )

    st.divider()
    submitted = st.form_submit_button("🔍 Predict")

# ── Prediction ────────────────────────────────────────────────────────────────
if submitted:
    payload = {
        "age": age,
        "sex": sex,
        "chest_pain_type": chest_pain_type,
        "resting_bp": resting_bp,
        "cholesterol": cholesterol,
        "fasting_bs": fasting_bs,
        "resting_ecg": resting_ecg,
        "max_hr": max_hr,
        "exercise_angina": exercise_angina,
        "oldpeak": oldpeak,
        "slope": slope,
    }

    with st.spinner("Getting prediction…"):
        try:
            response = requests.post(API_URL, json=payload, timeout=10)
            response.raise_for_status()
            data = response.json()

            result_label = data.get("result", "Unknown")
            prediction = data.get("prediction", -1)

            if prediction == 1:
                st.markdown(
                    f'<div class="result-box heart-disease">🚨 {result_label}</div>',
                    unsafe_allow_html=True,
                )
                st.warning(
                    "The model predicts a **high likelihood of heart disease**. "
                    "Please consult a medical professional for a proper diagnosis.",
                    icon="⚠️",
                )
            else:
                st.markdown(
                    f'<div class="result-box no-heart-disease">✅ {result_label}</div>',
                    unsafe_allow_html=True,
                )
                st.success(
                    "The model predicts **no heart disease**. "
                    "Keep maintaining a healthy lifestyle!",
                    icon="💚",
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "⚠️ Could not connect to the FastAPI server. "
                "Make sure it is running at **http://127.0.0.1:8000** "
                "(`uvicorn app:app --reload`).",
                icon="🔌",
            )
        except requests.exceptions.HTTPError as e:
            st.error(f"API error: {e}", icon="❌")
        except Exception as e:
            st.error(f"Unexpected error: {e}", icon="❌")

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.caption(
    "This tool is for educational and research purposes only. "
    "It is not a substitute for professional medical advice."
)
