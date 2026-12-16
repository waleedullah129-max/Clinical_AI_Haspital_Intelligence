
import streamlit as st

st.set_page_config(
    page_title="Clinical AI Platform",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #ffffff;
}
.subtitle {
    font-size: 18px;
    color: #94a3b8;
    margin-bottom: 25px;
}
.section-title {
    font-size: 25px;
    font-weight: 700;
    color: #ffffff;
    margin-top: 28px;
    margin-bottom: 18px;
}
.status-card, .metric-card, .module-card {
    background: #151f32;
    border: 1px solid #26354d;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 12px;
}
.status-label {
    color: #94a3b8;
    font-size: 14px;
}
.status-value {
    color: #4ade80;
    font-size: 17px;
    font-weight: 700;
    margin-top: 7px;
}
.metric-value {
    color: #ffffff;
    font-size: 32px;
    font-weight: 800;
}
.metric-label {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 5px;
    text-transform: uppercase;
}
.module-title {
    color: #ffffff;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 10px;
}
.module-text {
    color: #aab8cc;
    font-size: 14px;
    line-height: 1.6;
}
.disclaimer {
    background: #17243a;
    border-left: 4px solid #38bdf8;
    padding: 13px;
    border-radius: 6px;
    color: #cbd5e1;
    margin-top: 15px;
}
.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    margin-top: 30px;
    border-top: 1px solid #26354d;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🏥 Clinical AI Platform</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Hospital Intelligence & Clinical Decision Support System</div>',
    unsafe_allow_html=True
)

# System Status
st.markdown('<div class="section-title">System Status</div>', unsafe_allow_html=True)

s1, s2, s3 = st.columns(3)

with s1:
    st.markdown("""
    <div class="status-card">
        <div class="status-label">Database</div>
        <div class="status-value">● Connected (Demo)</div>
    </div>
    """, unsafe_allow_html=True)

with s2:
    st.markdown("""
    <div class="status-card">
        <div class="status-label">Risk Engine</div>
        <div class="status-value">● Ready (Demo)</div>
    </div>
    """, unsafe_allow_html=True)

with s3:
    st.markdown("""
    <div class="status-card">
        <div class="status-label">API</div>
        <div class="status-value">● UI Active</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer">
Research / educational prototype. Not intended for diagnosis or treatment.
</div>
""", unsafe_allow_html=True)

# Hospital Dashboard
st.markdown(
    '<div class="section-title">Hospital Intelligence Dashboard</div>',
    unsafe_allow_html=True
)

metrics = [
    ("100", "TOTAL PATIENTS"),
    ("275", "TOTAL ADMISSIONS"),
    ("107,727", "LAB EVENTS"),
    ("140", "ICU STAYS")
]

cols = st.columns(4)

for col, (value, label) in zip(cols, metrics):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

# Clinical Data Coverage
st.markdown(
    '<div class="section-title">Clinical Data Coverage</div>',
    unsafe_allow_html=True
)

coverage = [
    ("108", "Synthea Patients"),
    ("3,517", "Conditions"),
    ("3,850", "Medications"),
    ("105", "Allergies")
]

cols = st.columns(4)

for col, (value, label) in zip(cols, coverage):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{label}</div>
        </div>
        """, unsafe_allow_html=True)

# Modules
st.markdown(
    '<div class="section-title">AI Platform Modules</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="module-card">
        <div class="module-title">🧠 Patient Risk Prediction</div>
        <div class="module-text">
        AI-assisted risk stratification using patient demographic
        and clinical features.
        </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="module-card">
        <div class="module-title">💊 Medication Safety</div>
        <div class="module-text">
        Review medication history, allergies, and potential
        safety signals.
        </div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="module-card">
        <div class="module-title">🤖 Clinical Copilot</div>
        <div class="module-text">
        AI-assisted clinical information and patient-record
        summarization.
        </div>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
Clinical AI Platform • Hospital Intelligence System<br>
Research & Educational Prototype • Not intended for diagnosis or treatment
</div>
""", unsafe_allow_html=True)
