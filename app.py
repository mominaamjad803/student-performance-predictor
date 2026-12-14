```python
import streamlit as st
import pickle
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef2ff, #f5f3ff);
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #312e81;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 17px;
    margin-bottom: 30px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.07);
}

.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    color: white;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background: #3730a3;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Load Model
with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

# Header
st.markdown(
    '<div class="main-title">🎓 Student Performance AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart Student Marks Prediction Dashboard</div>',
    unsafe_allow_html=True
)

st.divider()

# Introduction
st.subheader("📚 Enter Student Information")
st.write("Fill in the details below to predict the student's final marks.")

# Input Section
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📖 Academic Grades")
    g1 = st.number_input("First Period Grade", 0, 20, 10)
    g2 = st.number_input("Second Period Grade", 0, 20, 10)
    studytime = st.selectbox("Weekly Study Time", [1, 2, 3, 4])

with col2:
    st.markdown("### 📊 Student Record")
    failures = st.number_input("Past Failures", 0, 4, 0)
    absences = st.number_input("Total Absences", 0, 100, 0)

st.divider()

# Prediction
if st.button("✨ Predict Student Marks"):

    data = pd.DataFrame(
        [[g1, g2, studytime, failures, absences]],
        columns=["G1", "G2", "studytime", "failures", "absences"]
    )

    prediction = model.predict(data)[0]

    st.subheader("🎯 Prediction Results")

    result_col1, result_col2 = st.columns(2)

    with result_col1:
        st.metric("Predicted Final Marks", f"{prediction:.2f} / 20")

    with result_col2:
        st.metric("Predicted Percentage", f"{(prediction / 20) * 100:.1f}%")

    if prediction >= 15:
        st.success("🌟 Excellent! The predicted performance is strong.")
    elif prediction >= 10:
        st.info("👍 Good effort! There is room for improvement.")
    else:
        st.warning("📘 More academic support and practice may help.")

    st.progress(max(0.0, min(1.0, float(prediction) / 20)))

# Footer
st.divider()
st.markdown(
    "<center>Made with ❤️ using Python, Machine Learning & Streamlit</center>",
    unsafe_allow_html=True
)
```
