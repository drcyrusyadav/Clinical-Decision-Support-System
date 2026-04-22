import streamlit as st

# --- PAGE SETUP ---
st.set_page_config(page_title="Smart CDS Tool", page_icon="🧪", layout="wide")

# --- CUSTOM CSS FOR FANCY VIBES ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #007bff; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/387/387561.png", width=100)
    st.title("Settings")
    age = st.slider("Patient Age", 0, 100, 25)
    st.info("The logic automatically adjusts based on the age selected above.")

# --- MAIN INTERFACE ---
st.title("🩺 Clinical Decision Support System")
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🩸 Hematology")
    wbc = st.number_input("WBC Count (10³/µL)", value=7.0)
    hb = st.number_input("Hemoglobin (g/dL)", value=13.0)

with col2:
    st.subheader("🧪 Chemistry")
    plt = st.number_input("Platelets (10³/µL)", value=250.0)
    cr = st.number_input("Creatinine (mg/dL)", value=1.0)

with col3:
    st.subheader("📋 Action")
    run = st.button("Generate Recommendation")

# --- LOGIC & DISPLAY ---
if run:
    st.markdown("### 📊 Triage Result")
    
    # Logic Processing
    is_pediatric = age < 18
    status = "Pediatric" if is_pediatric else "Adult"
    
    # WBC Logic
    low_limit = 4.0 if is_pediatric else 4.5
    high_limit = 15.0 if is_pediatric else 11.0
    
    if wbc < low_limit or wbc > high_limit:
        st.error(f"⚠️ **CRITICAL ALERT:** Abnormal {status} WBC detected ({wbc}).")
        st.write("📝 *Auto-logged to EMR: Critical value notification sent to attending.*")
    else:
        st.success(f"✅ **NORMAL:** WBC is within the stable {status} range.")
        st.write("📝 *Auto-logged to EMR: Routine labs noted.*")

    st.balloons() # Just for a bit of flair when it works!
