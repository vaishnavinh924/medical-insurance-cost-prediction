import streamlit as st
import numpy as np
import joblib
import matplotlib.pyplot as plt
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="🏥 Insurance Cost Predictor",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------
model = joblib.load("insurance_model.joblib")

# ---------------- CUSTOM CSS ----------------
page_bg = """
<style>

/* Background + Overlay */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        rgba(0, 0, 0, 0.75),
        rgba(0, 0, 0, 0.85)
    ),
    url("https://images.unsplash.com/photo-1505751172876-fa1923c5c528");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

/* Title */
h1 {
    color: #FFFFFF;
    text-align: center;
    font-weight: 800;
    text-shadow: 0px 4px 12px rgba(0,0,0,0.9);
}

/* Subtitle */
h4 {
    color: #DDDDDD;
    text-align: center;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: rgba(0, 0, 0, 0.85);
}

/* Labels */
label {
    color: #FFFFFF !important;
}

/* Button */
.stButton>button {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    font-size: 17px;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-weight: 600;
    border: none;
}

/* Card */
.result-card {
    background: rgba(255, 255, 255, 0.1);
    padding: 30px;
    border-radius: 15px;
    text-align: center;
    backdrop-filter: blur(12px);
    box-shadow: 0px 4px 20px rgba(0,0,0,0.6);
    margin-top: 20px;
}

/* Footer */
.footer {
    text-align: center;
    color: white;
    margin-top: 30px;
}

</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<h1>🏥 Medical Insurance Cost Predictor</h1>", unsafe_allow_html=True)
st.markdown("<h4>AI-powered Healthcare Cost Estimation Dashboard</h4>", unsafe_allow_html=True)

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

    # Result Card
    st.markdown(f"""
    <div class="result-card">
        <h2 style="color:#FFD700;">💰 Estimated Cost</h2>
        <h1 style="color:white;">${prediction:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- CHARTS ----------------

    st.subheader("📊 Cost Visualization")

    col1, col2 = st.columns(2)

    # Chart 1: Prediction Bar
    with col1:
        fig1, ax1 = plt.subplots()
        ax1.barh(["Insurance Cost"], [prediction])
        ax1.set_title("Predicted Cost")
        st.pyplot(fig1)

    # Chart 2: BMI Impact
    with col2:
        bmi_range = np.linspace(10, 50, 50)
        bmi_preds = [
            model.predict([[age, sex_val, b, children, smoker_val,
                            region_northwest, region_southeast, region_southwest]])[0]
            for b in bmi_range
        ]

        fig2, ax2 = plt.subplots()
        ax2.plot(bmi_range, bmi_preds)
        ax2.set_xlabel("BMI")
        ax2.set_ylabel("Cost")
        ax2.set_title("BMI vs Predicted Cost")
        st.pyplot(fig2)

    # Chart 3: Age Impact
    st.subheader("📈 Age Impact on Cost")

    age_range = np.arange(18, 80)
    age_preds = [
        model.predict([[a, sex_val, bmi, children, smoker_val,
                        region_northwest, region_southeast, region_southwest]])[0]
        for a in age_range
    ]

    fig3, ax3 = plt.subplots()
    ax3.plot(age_range, age_preds)
    ax3.set_xlabel("Age")
    ax3.set_ylabel("Cost")
    ax3.set_title("Age vs Predicted Cost")
    st.pyplot(fig3)

    # Chart 4: Smoker vs Non-Smoker
    st.subheader("🔥 Smoking Impact")

    smoker_pred = model.predict([[age, sex_val, bmi, children, 1,
                                  region_northwest, region_southeast, region_southwest]])[0]

    non_smoker_pred = model.predict([[age, sex_val, bmi, children, 0,
                                      region_northwest, region_southeast, region_southwest]])[0]

    fig4, ax4 = plt.subplots()
    ax4.bar(["Non-Smoker", "Smoker"], [non_smoker_pred, smoker_pred])
    ax4.set_title("Impact of Smoking on Cost")
    st.pyplot(fig4)

# ---------------- FOOTER ----------------
st.markdown("<div class='footer'>✨ Built with Streamlit | ML Dashboard Project</div>", unsafe_allow_html=True)