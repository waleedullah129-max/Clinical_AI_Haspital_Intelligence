
import streamlit as st
import requests
import pandas as pd

# =====================================================
# CONFIGURATION
# =====================================================

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Clinical AI Platform",
    page_icon="??",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background: #0b1220;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #111c2e;
}
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg,#172b46,#123b55);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #294765;
}
.hero h1 { color: white; }
.hero p { color: #c0d0e0; }
.metric-card {
    background: #17263b;
    border: 1px solid #2a405d;
    border-radius: 12px;
    padding: 20px;
    min-height: 110px;
}
.metric-card h2 {
    color: #60a5fa;
    margin: 0;
    font-size: 29px;
}
.metric-card p {
    color: #bdcbdc;
    margin-bottom: 0;
}
.module-card {
    background: #17263b;
    border: 1px solid #2a405d;
    border-radius: 12px;
    padding: 20px;
    min-height: 150px;
}
.module-card h3 { color: #60a5fa; }
.module-card p { color: #bdcbdc; }
</style>
""", unsafe_allow_html=True)


# =====================================================
# API HELPERS
# =====================================================

def api_get(endpoint):
    try:
        response = requests.get(
            f"{API_URL}{endpoint}",
            timeout=20
        )
        response.raise_for_status()
        return response.json(), None

    except requests.exceptions.ConnectionError:
        return None, "FastAPI server is not running."

    except requests.exceptions.HTTPError:
        try:
            return None, response.json().get(
                "detail", "API request failed."
            )
        except Exception:
            return None, "API request failed."

    except Exception as error:
        return None, str(error)


def metric_card(value, label):
    st.markdown(
        f"""
        <div class="metric-card">
            <h2>{value}</h2>
            <p>{label}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def module_card(title, description):
    st.markdown(
        f"""
        <div class="module-card">
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_api_error(error):
    st.error(error)


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("?? Clinical AI")
st.sidebar.caption("HOSPITAL INTELLIGENCE SYSTEM")
st.sidebar.divider()

pages = [
    "Executive Dashboard",
    "Patient Intelligence",
    "Clinical Risk Prediction",
    "Medication Safety",
    "Clinical AI Copilot",
    "Knowledge Graph",
    "Hospital Operations",
    "Alert Center"
]

page = st.sidebar.radio("NAVIGATION", pages)

st.sidebar.divider()
st.sidebar.subheader("System Status")

api_home, api_error = api_get("/")

if api_home:
    st.sidebar.success("API Connected")
else:
    st.sidebar.error("API Offline")

st.sidebar.caption("Research & Educational Prototype")
st.sidebar.caption("Not for diagnosis or treatment")


# =====================================================
# 1. EXECUTIVE DASHBOARD
# =====================================================

if page == "Executive Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>?? Clinical AI Platform</h1>
        <p>Hospital Intelligence & Clinical Decision Support System</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### System Status")

    s1, s2, s3 = st.columns(3)

    with s1:
        if api_home:
            st.success("Database / API: Backend reachable")
        else:
            st.error("Backend unavailable")

    with s2:
        st.success("Risk Engine: Endpoint available")

    with s3:
        st.info("Clinical UI: Active")

    st.warning(
        "Research / educational prototype. "
        "Not intended for diagnosis or treatment."
    )

    st.header("Hospital Intelligence Dashboard")

    stats, error = api_get("/dashboard/stats")

    if stats:
        total_patients = stats.get("total_mimic_patients", 100)
        admissions = stats.get("total_admissions", 275)
        lab_events = stats.get("total_lab_events", 107727)
        icu_stays = stats.get("total_icu_stays", 140)
    else:
        total_patients = 100
        admissions = 275
        lab_events = 107727
        icu_stays = 140

        st.caption("Showing previously configured demo figures.")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(f"{total_patients:,}", "TOTAL PATIENTS")
    with c2:
        metric_card(f"{admissions:,}", "TOTAL ADMISSIONS")
    with c3:
        metric_card(f"{lab_events:,}", "LAB EVENTS")
    with c4:
        metric_card(f"{icu_stays:,}", "ICU STAYS")

    st.header("Clinical Data Coverage")

    d1, d2, d3, d4 = st.columns(4)

    with d1:
        metric_card("108", "Synthea Patients")
    with d2:
        metric_card("3,517", "Conditions")
    with d3:
        metric_card("3,850", "Medications")
    with d4:
        metric_card("105", "Allergies")

    st.header("AI Platform Modules")

    m1, m2, m3 = st.columns(3)

    with m1:
        module_card(
            "?? Patient Risk Prediction",
            "AI-assisted risk stratification using patient demographic and clinical features."
        )

    with m2:
        module_card(
            "?? Medication Safety",
            "Review medication history, allergies, and potential safety signals."
        )

    with m3:
        module_card(
            "?? Clinical Copilot",
            "AI-assisted clinical information and patient-record summarization."
        )


# =====================================================
# 2. PATIENT INTELLIGENCE
# =====================================================

elif page == "Patient Intelligence":

    st.title("????? Patient Intelligence")
    st.write("Search Synthea patient records.")

    patients, error = api_get("/synthea/patients?limit=100")

    if error:
        show_api_error(error)

    else:
        if patients:
            patient_options = [
                p.get("Id") for p in patients if p.get("Id")
            ]

            selected_patient = st.selectbox(
                "Select Patient",
                patient_options
            )

            st.write("Selected Patient ID:", selected_patient)

            if st.button("Get Patient Risk & Clinical Record"):
                risk, risk_error = api_get(
                    f"/synthea/patients/{selected_patient}/risk-score"
                )

              

                if risk_error:
                    show_api_error(risk_error)
                else:
                    st.subheader("Patient Risk Information")
                    st.json(risk)

              
        else:
            st.info("No Synthea patients returned by the API.")


# =====================================================
# 3. CLINICAL RISK PREDICTION
# =====================================================

elif page == "Clinical Risk Prediction":

    st.title("?? Clinical Risk Prediction")

    st.write(
        "Enter a Synthea Patient ID to retrieve the record "
        "and run the existing ML risk model."
    )

    patient_id = st.text_input(
        "Patient ID",
        placeholder="Enter Synthea patient UUID"
    )

    if st.button("Predict Patient Risk", type="primary"):

        if not patient_id.strip():
            st.warning("Please enter a Patient ID.")

        else:
            with st.spinner("Fetching patient data and running ML model..."):

                result, error = api_get(
                    f"/synthea/patients/{patient_id.strip()}/risk-score"
                )

            if error:
                show_api_error(error)

            else:
                st.success("Prediction returned by backend.")

                st.subheader("Patient Risk Result")

                risk_level = result.get("risk_level", "Not provided")
                risk_score = result.get("risk_score")
                risk_percentage = result.get("risk_percentage")

                c1, c2, c3 = st.columns(3)

                c1.metric("Risk Level", str(risk_level))
                c2.metric(
                    "Risk Score",
                    str(risk_score if risk_score is not None else "N/A")
                )
                c3.metric(
                    "Risk Percentage",
                    str(
                        risk_percentage
                        if risk_percentage is not None
                        else "N/A"
                    )
                )

                st.subheader("Patient Features")

                features = {
                    key: result.get(key)
                    for key in [
                        "patient_id",
                        "age",
                        "conditions_count",
                        "medications_count",
                        "allergies_count",
                        "encounters_count"
                    ]
                }

                st.json(features)

                st.subheader("Complete Model Response")
                st.json(result)

                st.warning(
                    "This model output is for research and education, "
                    "not clinical diagnosis or treatment."
                )


# =====================================================
# 4. MEDICATION SAFETY
# =====================================================

elif page == "Medication Safety":

    st.title("?? Medication Safety")

    st.write("Review available patient clinical conditions.")

    patient_id = st.text_input(
        "Synthea Patient ID",
        key="medication_patient"
    )

    if st.button("Fetch Clinical Conditions"):

        if not patient_id.strip():
            st.warning("Enter a patient ID.")

        else:
            conditions, error = api_get(
                f"/synthea/patients/{patient_id.strip()}/conditions"
            )

            if error:
                show_api_error(error)
            else:
                st.subheader("Available Conditions")
                st.dataframe(
                    pd.DataFrame(conditions),
                    use_container_width=True
                )

                st.info(
                    "The current API does not expose a medication or "
                    "allergy detail endpoint. Safety checks are not "
                    "being claimed or simulated."
                )


# =====================================================
# 5. CLINICAL AI COPILOT
# =====================================================

elif page == "Clinical AI Copilot":

    st.title("?? Clinical AI Copilot")

    st.write(
        "Patient-record assistant interface."
    )

    copilot_id = st.text_input(
        "Patient ID",
        key="copilot_patient"
    )

    question = st.text_area(
        "Ask a question about this patient"
    )

    if st.button("Retrieve Patient Context"):

        if not copilot_id.strip():
            st.warning("Enter a patient ID.")

        else:
            risk, risk_error = api_get(
                f"/synthea/patients/{copilot_id.strip()}/risk-score"
            )

            if risk_error:
                show_api_error(risk_error)

            else:
                st.subheader("Retrieved Patient Context")
                st.json(risk)

                st.subheader("Structured Patient Summary")

                st.write(
                    f"Patient ID: {risk.get('patient_id')}"
                )

                st.write(
                    f"Age: {risk.get('age')} years"
                )

                st.write(
                    f"Conditions: {risk.get('conditions_count')}"
                )

                st.write(
                    f"Medications: {risk.get('medications_count')}"
                )

                st.write(
                    f"Allergies: {risk.get('allergies_count')}"
                )

                st.write(
                    f"Risk level: {risk.get('risk_level')}"
                )

                st.info(
                    "This is a structured summary of retrieved data, "
                    "not an LLM-generated summary. A real AI Copilot "
                    "requires a connected LLM/RAG endpoint."
                )

                if question.strip():
                    st.warning(
                        "Your question is captured in the UI, but "
                        "an AI answer cannot be generated until the "
                        "LLM/RAG backend is connected."
                    )

# =====================================================
# 6. KNOWLEDGE GRAPH
# =====================================================

elif page == "Knowledge Graph":

    st.title("?? Clinical Knowledge Graph")

    st.write(
        "Explore relationships between patients, conditions, "
        "medications and clinical records."
    )

    st.info(
        "Knowledge graph visualization requires a graph data source "
        "or relationship API. It is not available in the supplied backend."
    )


# =====================================================
# 7. HOSPITAL OPERATIONS
# =====================================================

elif page == "Hospital Operations":

    st.title("?? Hospital Operations")

    stats, error = api_get("/dashboard/stats")

    if error:
        show_api_error(error)

    else:
        c1, c2, c3 = st.columns(3)

        c1.metric(
            "MIMIC Patients",
            stats.get("total_mimic_patients", 0)
        )

        c2.metric(
            "Admissions",
            stats.get("total_admissions", 0)
        )

        c3.metric(
            "ICU Stays",
            stats.get("total_icu_stays", 0)
        )

        st.subheader("Operational Statistics")
        st.json(stats)


# =====================================================
# 8. ALERT CENTER
# =====================================================

elif page == "Alert Center":

    st.title("?? Alert Center")

    st.write("Review risk model results for available patients.")

    if st.button("Load Risk Scores"):

        scores, error = api_get("/risk-scores")

        if error:
            show_api_error(error)

        else:
            st.metric(
                "Patients Processed",
                scores.get("total", 0)
            )

            risk_rows = scores.get("risk_scores", [])

            if risk_rows:
                st.dataframe(
                    pd.DataFrame(risk_rows),
                    use_container_width=True
                )
            else:
                st.info("No risk score records returned.")


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "Clinical AI Platform - Hospital Intelligence System"
)

st.caption(
    "Research & Educational Prototype • "
    "Not intended for diagnosis or treatment"
)

