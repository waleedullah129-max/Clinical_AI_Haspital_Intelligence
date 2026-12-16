
import streamlit as st
from sqlalchemy import create_engine

DATABASE_URL = st.secrets["database"]["url"]

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

print("Neon database configuration loaded successfully.")
