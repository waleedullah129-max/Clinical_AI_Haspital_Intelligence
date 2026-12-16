import streamlit as st

st.set_page_config(
    page_title="Clinical AI Platform",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Clinical AI Platform")
st.subheader("Hospital Intelligence Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Patients", "100")

with col2:
    st.metric("Total Admissions", "275")

with col3:
    st.metric("Lab Events", "107,727")

with col4:
    st.metric("ICU Stays", "140")

st.success("Clinical AI Dashboard successfully started.")