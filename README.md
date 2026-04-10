# 🏥 Insurance Cost Prediction Dashboard

A **Machine Learning-powered web application** that predicts medical insurance costs based on user health and lifestyle inputs.
Built using **Python, Scikit-learn, and Streamlit**, this project features a **modern dashboard UI with interactive visual insights**.

---

## 🚀 Live Demo

👉(https://vaishnavinh924-medical-insurance-cost-prediction-app4-7r0otx.streamlit.app/)

---

## 📌 Project Overview

This application estimates **medical insurance charges** using key factors such as:

* 👤 Age
* ⚖️ Body Mass Index (BMI)
* 🚬 Smoking Status
* 👨‍👩‍👧 Number of Children
* 🌍 Region

The goal is to help users understand how different features impact insurance costs through **predictions + visual analytics**.

---

## 🧠 Machine Learning Details

* **Model Used:** Multiple Linear Regression
* **Target Variable:** `charges`
* **Preprocessing:**

  * Label Encoding (`sex`, `smoker`)
  * One-Hot Encoding (`region`)
* **Evaluation Metrics:**

  * MAE (Mean Absolute Error)
  * MSE (Mean Squared Error)
  * R² Score
* **Model Saving:** Joblib

---

## 📊 Features

| Feature  | Description          |
| -------- | -------------------- |
| age      | Age of individual    |
| sex      | Gender               |
| bmi      | Body Mass Index      |
| children | Number of dependents |
| smoker   | Smoking status       |
| region   | Residential region   |

---

## 🎯 Output

* 💰 Predicted Insurance Cost
* 📊 Interactive Visualizations:

  * BMI vs Cost
  * Age vs Cost
  * Smoker vs Non-Smoker Comparison
  * Prediction Graph

---

## 🎨 UI Highlights

* 🌄 Classy background with dark overlay
* 💎 Glassmorphism card design
* ✨ Smooth animations (progress bar)
* 📊 Dashboard-style layout
* 🎯 Clean and user-friendly interface

---

## 📂 Project Structure

```bash
insurance-cost-prediction-dashboard/
│
├── app.py                      # Streamlit app
├── insurance_model.joblib      # Trained model
├── insurance.csv               # Dataset
├── notebook.ipynb              # EDA + training
├── requirements.txt            # Dependencies
└── README.md                   # Documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/insurance-cost-prediction-dashboard.git
cd insurance-cost-prediction-dashboard
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the application

```bash
streamlit run app.py
```

---

## 📦 Requirements

```txt
streamlit
numpy
pandas
matplotlib
scikit-learn
joblib
seaborn
```

---

## 📊 Key Insights

* 🚬 Smokers have significantly higher insurance costs
* ⚖️ Higher BMI leads to increased medical expenses
* 👤 Age has a positive correlation with cost

---

## 🔥 Future Enhancements

* 📊 Add Plotly interactive charts
* 🧠 Integrate SHAP explainability
* 🌐 Deploy on Streamlit Cloud
* 🤖 Experiment with advanced models (XGBoost, Random Forest)
* 📱 Improve mobile responsiveness

---

## 📸 Screenshots

<img width="1859" height="792" alt="image" src="https://github.com/user-attachments/assets/f66e30e5-3a4d-49fb-980d-a0bd8d0b6025" />
<img width="1886" height="796" alt="image" src="https://github.com/user-attachments/assets/9d63eb91-aa6a-4ea8-b5e2-175edc72fb8b" />


---

## 🙌 Acknowledgements

* Kaggle Insurance Dataset
* Scikit-learn Documentation
* Streamlit Community

---

## 👩‍💻 Author

**Vaishnavi N H**
Data Analyst | Machine Learning Enthusiast | Python Developer

* 🔗 LinkedIn: www.linkedin.com/in/vaishnavi-kavale-348a4b1b0
* 💻 GitHub: (https://github.com/vaishnavinh924)

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!

---
