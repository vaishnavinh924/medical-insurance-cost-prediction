import streamlit as st
import numpy as np
import joblib
import matplotlib.pyplot as plt
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Insurance Predictor", layout="wide")

# ---------------- LOAD MODEL ----------------
model = joblib.load("insurance_model.joblib")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* PREMIUM BACKGROUND */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        rgba(18, 18, 30, 0.92),
        rgba(25, 25, 45, 0.95)
    ),
    url("https://images.unsplash.com/photo-1516542076529-1ea3854896f2");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

/* TITLE */
h1 {
    color: #ffffff;
    text-align: center;
    font-weight: 800;
    text-shadow: 0px 4px 15px rgba(0,0,0,0.9);
}

h4 {
    color: #dcdcdc;
    text-align: center;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: rgba(0,0,0,0.75);
}

/* LABELS */
label {
    color: #ffffff !important;
}

/* BUTTON */
.stButton>button {
    background: linear-gradient(135deg, #5f9cff, #8f6bff);
    color: white;
    border-radius: 10px;
    height: 3em;
    font-weight: bold;
    border: none;
    transition: 0.3s;
}
.stButton>button:hover {
    transform: scale(1.05);
    box-shadow: 0px 6px 20px rgba(0,0,0,0.5);
}

/* CARD */
.card {
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 15px;
    backdrop-filter: blur(15px);
    box-shadow: 0px 8px 30px rgba(0,0,0,0.6);
    margin-top: 20px;
}

/* METRIC CARD */
.metric {
    background: rgba(255,255,255,0.07);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    margin: 10px;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #cccccc;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1>🏥 Medical Insurance Cost Predictor</h1>", unsafe_allow_html=True)
st.markdown("<h4>AI-powered Smart Healthcare Cost Dashboard</h4>", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.header("🔧 Enter Details")

age = st.sidebar.slider("Age", 18, 100, 25)
sex = st.sidebar.selectbox("Sex", ["Male", "Female"])
bmi = st.sidebar.slider("BMI", 10.0, 50.0, 25.0)
children = st.sidebar.slider("Children", 0, 5, 0)
smoker = st.sidebar.selectbox("Smoker", ["Yes", "No"])
region = st.sidebar.selectbox("Region", ["northwest", "northeast", "southeast", "southwest"])

# Encoding
sex_val = 0 if sex == "Male" else 1
smoker_val = 1 if smoker == "Yes" else 0

region_northwest = 1 if region == "northwest" else 0
region_southeast = 1 if region == "southeast" else 0
region_southwest = 1 if region == "southwest" else 0

input_data = np.array([[age, sex_val, bmi, children, smoker_val,
                        region_northwest, region_southeast, region_southwest]])

# ---------------- PREDICTION ----------------
if st.button("🚀 Predict Insurance Cost"):

    # Animation
    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    prediction = model.predict(input_data)[0]

    st.success("✅ Prediction Completed!")

    # ---------------- RESULT CARD ----------------
    st.markdown(f"""
    <div class="card">
        <h3 style="color:#bbbbbb;">Estimated Insurance Cost</h3>
        <h1 style="color:white; font-size:45px;">${prediction:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- METRICS (IMPRESSIVE 🔥) ----------------
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"<div class='metric'><h4>Age</h4><h2>{age}</h2></div>", unsafe_allow_html=True)

    with col2:
        st.markdown(f"<div class='metric'><h4>BMI</h4><h2>{bmi}</h2></div>", unsafe_allow_html=True)

    with col3:
        st.markdown(f"<div class='metric'><h4>Smoker</h4><h2>{smoker}</h2></div>", unsafe_allow_html=True)

    # ---------------- CHARTS ----------------

    col1, col2 = st.columns(2)

    # Chart 1: Prediction Bar
    with col1:
        st.subheader("📊 Predicted Cost")
        fig1, ax1 = plt.subplots()
        ax1.bar(["Cost"], [prediction])
        ax1.set_title("Insurance Cost")
        st.pyplot(fig1)

    # Chart 2: BMI Trend
    with col2:
        st.subheader("📈 BMI Impact")
        bmi_range = np.linspace(10, 50, 50)
        preds = [model.predict([[age, sex_val, b, children, smoker_val,
                                 region_northwest, region_southeast, region_southwest]])[0]
                 for b in bmi_range]

        fig2, ax2 = plt.subplots()
        ax2.plot(bmi_range, preds)
        ax2.set_title("BMI vs Cost")
        st.pyplot(fig2)

    # Chart 3: Age Trend
    st.subheader("📊 Age Impact on Cost")
    age_range = np.arange(18, 80)
    preds_age = [model.predict([[a, sex_val, bmi, children, smoker_val,
                                region_northwest, region_southeast, region_southwest]])[0]
                 for a in age_range]

    fig3, ax3 = plt.subplots()
    ax3.plot(age_range, preds_age)
    ax3.set_title("Age vs Cost")
    st.pyplot(fig3)

# ---------------- FOOTER ----------------
st.markdown("<div class='footer'>✨ Built with Streamlit | Premium ML Dashboard</div>", unsafe_allow_html=True)