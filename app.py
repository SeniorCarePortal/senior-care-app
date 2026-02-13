import streamlit as st
from datetime import datetime

st.title("senior care management panel")
st.write("---")


senior_name=st.text_input("senior name:")
caregiver_name=st.text_input("caregiver name:")
client_name=st.text_input("client faily name:")
st.write("---")
col1,col2=st.columns(2)
with col1:
    sugar=st.number_input("blood sugar(mg/dl):",min_value=0)
with col2:
    pressure=st.text_input("blood pressure:")
shift=st.radio("shift type:",["day shift","24-hour care"])
activities=st.text_area("activities & care details:")
if st.button("submit final report"):
    st.success("report saved and ready for family review!")