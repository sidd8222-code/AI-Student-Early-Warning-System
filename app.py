import streamlit as st
import pickle
import numpy as np
from src.risk_engine import calculate_risk

model = pickle.load(open("model/risk_model.pkl", "rb"))

st.title("AI Student Early Warning System")

attendance = st.slider("Attendance (%)", 0, 100, 75)
study_hours = st.slider("Study Hours per Day", 0, 10, 3)
marks = st.slider("Internal Marks", 0, 100, 60)
assignments = st.slider("Assignments Completed (%)", 0, 100, 70)
discipline = st.slider("Discipline Cases", 0, 5, 0)

if st.button("Analyze Risk"):
    input_data = np.array([[attendance, study_hours, marks, assignments, discipline]])
    prediction = model.predict(input_data)

    risk_score = calculate_risk(attendance, marks, assignments)

    st.write("Risk Score:", risk_score)

    if risk_score >= 70:
        st.error("HIGH RISK – Immediate Action Required")
    elif risk_score >= 40:
        st.warning("MEDIUM RISK – Monitoring Needed")
    else:
        st.success("LOW RISK – Student Safe")
