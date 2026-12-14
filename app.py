
import streamlit as st
import pickle
import pandas as pd

with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Student Performance Predictor")
st.write("Predict your final student marks")

g1 = st.number_input("First Period Grade", 0, 20, 10)
g2 = st.number_input("Second Period Grade", 0, 20, 10)
studytime = st.selectbox("Study Time", [1, 2, 3, 4])
failures = st.number_input("Past Failures", 0, 4, 0)
absences = st.number_input("Absences", 0, 100, 0)

if st.button("Predict Marks"):
    data = pd.DataFrame([[g1, g2, studytime, failures, absences]],
        columns=["G1", "G2", "studytime", "failures", "absences"])

    prediction = model.predict(data)[0]

    st.success(f"Predicted Final Marks: {prediction:.2f}/20")
