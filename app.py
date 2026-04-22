import streamlit as st

st.set_page_config(page_title="CDS Tool", page_icon="🏥")

st.title("🏥 Clinical Decision Support Tool")
st.write("Enter patient data for triage logic.")

# Age Input
age = st.number_input("Patient Age", min_value=0, max_value=120, value=25)

# Lab Inputs
col1, col2 = st.columns(2)
with col1:
    wbc = st.number_input("WBC Count", value=7.0)
with col2:
    hb = st.number_input("Hemoglobin", value=13.0)

# Logic Button
if st.button("RUN TRIAGE"):
    if age < 18:
        st.info(f"Pediatric Logic: Age {age}")
        if wbc > 15.0 or wbc < 4.0:
            st.error("🚨 Abnormal Pediatric WBC!")
        else:
            st.success("✅ Normal Range.")
    else:
        st.info(f"Adult Logic: Age {age}")
        if wbc > 11.0 or wbc < 4.5:
            st.error("🚨 Abnormal Adult WBC!")
        else:
            st.success("✅ Normal Range.")
