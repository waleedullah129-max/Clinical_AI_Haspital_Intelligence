
import streamlit as st

st.set_page_config(
    page_title="Clinical AI Platform",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)
from sqlalchemy import text
from database import engine

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version()"))
        st.success("Neon PostgreSQL Connected Successfully!")
        st.write(result.scalar())

except Exception as e:
    st.error("Database connection failed")
    st.code(str(e))
# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #111c30;
    border-right: 1px solid #26354d;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #ffffff !important;
}
p, label {
    color: #cbd5e1;
}
div[data-testid="stMetric"] {
    background: #151f32;
    border: 1px solid #26354d;
    padding: 18px;
    border-radius: 12px;
}
div[data-testid="stMetricValue"] {
    color: #ffffff;
}
.stButton button {
    border-radius: 8px;
}
.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    border-top: 1px solid #26354d;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR NAVIGATION ----------------

with st.sidebar:
    st.markdown("# 🏥 Clinical AI")
    st.caption("HOSPITAL INTELLIGENCE SYSTEM")
    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Select Module",
        [
            "Dashboard",
            "Patient Records",
            "Patient Risk Prediction",
            "Medication Safety",
            "Clinical Copilot",
            "Knowledge Graph",
            "Alert Center",
            "System Status"
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown("**System Status**")
    st.success("Clinical UI Active")
    st.caption("Research & Educational Prototype")
    st.caption("Not for diagnosis or treatment")

# ---------------- HEADER ----------------

st.title("🏥 Clinical AI Platform")
st.caption("Hospital Intelligence & Clinical Decision Support System")

st.info(
    "Research / educational prototype. "
    "Not intended for diagnosis or treatment."
)

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.header("Hospital Intelligence Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Patients", "100")
    c2.metric("Total Admissions", "275")
    c3.metric("Lab Events", "107,727")
    c4.metric("ICU Stays", "140")

    st.header("Clinical Data Coverage")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Synthea Patients", "108")
    c2.metric("Conditions", "3,517")
    c3.metric("Medications", "3,850")
    c4.metric("Allergies", "105")

    st.header("AI Platform Modules")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.subheader("🧠 Patient Risk Prediction")
        st.write("AI-assisted patient risk stratification.")

    with c2:
        st.subheader("💊 Medication Safety")
        st.write("Review medications and allergy information.")

    with c3:
        st.subheader("🤖 Clinical Copilot")
        st.write("AI-assisted clinical information and summaries.")

# ---------------- PATIENT RECORDS ---------------

   
elif page == "Patient Records":

    from risk_engine import (
        list_patient_ids,
        get_patient_record,
        predict_risk_for_patient
    )

    st.header("👥 Patient Records")
    st.write("Search a demo patient and view available clinical data.")

    try:
        with st.spinner("Loading patient IDs..."):
            patient_ids = list_patient_ids()

        if not patient_ids:
            st.warning(
                "No patient IDs found. Check database connection "
                "and Synthea patient records."
            )

        else:
            st.success(f"{len(patient_ids)} patient IDs available.")

            search_id = st.text_input(
                "Enter Patient UUID",
                placeholder="Paste the complete patient ID"
            )

            selected_id = None

            if search_id.strip():
                selected_id = search_id.strip()

            else:
                selected_id = st.selectbox(
                    "Or select a patient",
                    options=patient_ids
                )

            if st.button("🔍 Search Patient", type="primary"):

                with st.spinner("Retrieving patient information..."):
                    patient = get_patient_record(selected_id)

                if patient is None:
                    st.error("Patient not found.")

                else:
                    st.success("Patient record found!")

                    st.subheader("Patient Information")

                    c1, c2 = st.columns(2)

                    c1.metric("Age", patient["age"])
                    c2.metric(
                        "Conditions",
                        patient["conditions_count"]
                    )

                    c1.metric(
                        "Medications",
                        patient["medications_count"]
                    )

                    c2.metric(
                        "Allergies",
                        patient["allergies_count"]
                    )

                    st.write(
                        "Patient ID:",
                        patient["Id"]
                    )

                    st.write(
                        "Birth Date:",
                        str(patient["BIRTHDATE"])
                    )

                    st.write(
                        "Encounters:",
                        patient["encounters_count"]
                    )

                    st.divider()
                    st.subheader("🧠 AI Risk Prediction")

                    with st.spinner("Running the demo risk model..."):
                        prediction = predict_risk_for_patient(
                            selected_id
                        )

                    if prediction is None:
                        st.error(
                            "Prediction unavailable. Check model file "
                            "and database connection."
                        )

                    else:
                        st.metric(
                            "Risk Score",
                            f'{prediction["risk_percentage"]}%'
                        )

                        st.subheader(
                            f'Risk Category: {prediction["risk_level"]}'
                        )

                        st.write("Model explanation:")

                        for reason in prediction["explanation"]:
                            st.write(f"• {reason}")

                        st.caption(
                            "Research/demo model output only. "
                            "Not clinically validated."
                        )

    except Exception as e:
        st.error("Unable to load patient records.")
        st.code(str(e))


# ---------------- RISK PREDICTION ----------------

elif page == "Patient Risk Prediction":

    st.header("🧠 Patient Risk Prediction")
    st.write("Clinical risk prediction module.")

    patient_id = st.text_input("Enter Patient ID")

    if st.button("Run Risk Assessment"):
        st.warning(
            "Risk prediction interface is ready. "
            "The existing risk engine endpoint must be connected "
            "before running an assessment."
        )

# ---------------- MEDICATION SAFETY ----------------

elif page == "Medication Safety":

    st.header("💊 Medication Safety")
    st.write("Medication history, allergy information and safety signals.")

    patient_id = st.text_input("Enter Patient ID", key="med_patient")

    if st.button("Review Medication Safety"):
        st.warning(
            "Connect the existing medication safety module "
            "to display patient-specific results."
        )

# ---------------- CLINICAL COPILOT ----------------

elif page == "Clinical Copilot":

    st.header("🤖 Clinical Copilot")
    st.write("Clinical information and patient-record summarization.")

    question = st.text_area(
        "Enter your question",
        placeholder="Ask a question about the available demo data..."
    )

    if st.button("Submit Question"):
        st.info(
            "Copilot interface is ready. "
            "Connect your existing copilot backend to generate answers."
        )

# ---------------- KNOWLEDGE GRAPH ----------------

elif page == "Knowledge Graph":

    st.header("🕸️ Knowledge Graph")
    st.write("Explore relationships between clinical entities.")

    st.info("Connect the existing knowledge graph module to display its data.")

# ---------------- ALERT CENTER ----------------

elif page == "Alert Center":

    st.header("🔔 Alert Center")
    st.write("Clinical alerts and safety notifications.")

    st.info("Connect your existing alert center module to display alerts.")

# ---------------- SYSTEM STATUS ----------------

elif page == "System Status":

    st.header("⚙️ System Status")

    st.write("Clinical UI")
    st.success("Active")

    st.write("Backend")
    st.info("Check backend connection separately.")

    st.write("Database")
    st.info("Check database connection separately.")

    st.write("Risk Engine")
    st.info("Check risk engine endpoint separately.")

# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
Clinical AI Platform • Hospital Intelligence System<br>
Research & Educational Prototype • Not intended for diagnosis or treatment
</div>
""", unsafe_allow_html=True)
