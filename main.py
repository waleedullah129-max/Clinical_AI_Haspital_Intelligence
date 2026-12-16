from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from src.database import engine
from src.risk_engine import predict_risk_for_patient

import pandas as pd
from datetime import datetime


app = FastAPI(title="Clinical AI Platform API")


# ============================================================
# HOME
# ============================================================

@app.get("/")
def home():
    return {
        "message": "Clinical AI Platform API chal raha hai!"
    }


# ============================================================
# MIMIC PATIENT
# ============================================================

@app.get("/mimic/patients/{subject_id}")
def get_mimic_patient(subject_id: int):

    query = text("""
        SELECT *
        FROM mimic_patients
        WHERE subject_id = :sid
    """)

    with engine.connect() as conn:
        row = conn.execute(
            query,
            {"sid": subject_id}
        ).mappings().first()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Patient nahi mila"
        )

    return dict(row)


# ============================================================
# MIMIC DIAGNOSES
# ============================================================

@app.get("/mimic/patients/{subject_id}/diagnoses")
def get_mimic_diagnoses(subject_id: int):

    query = text("""
        SELECT *
        FROM mimic_diagnoses
        WHERE subject_id = :sid
    """)

    with engine.connect() as conn:
        rows = conn.execute(
            query,
            {"sid": subject_id}
        ).mappings().all()

    return [dict(row) for row in rows]


# ============================================================
# MIMIC ICU STAYS
# ============================================================

@app.get("/mimic/patients/{subject_id}/icustays")
def get_mimic_icustays(subject_id: int):

    query = text("""
        SELECT *
        FROM mimic_icustays
        WHERE subject_id = :sid
    """)

    with engine.connect() as conn:
        rows = conn.execute(
            query,
            {"sid": subject_id}
        ).mappings().all()

    return [dict(row) for row in rows]


# ============================================================
# SYNTHEA PATIENTS
# ============================================================

@app.get("/synthea/patients")
def get_synthea_patients(limit: int = 10):

    query = text("""
        SELECT *
        FROM synthea_patients
        LIMIT :lim
    """)

    with engine.connect() as conn:
        rows = conn.execute(
            query,
            {"lim": limit}
        ).mappings().all()

    return [dict(row) for row in rows]


# ============================================================
# SYNTHEA PATIENT RISK SCORE
# ============================================================


# ============================================================
# SYNTHEA PATIENT RISK SCORE
# ============================================================

@app.get("/synthea/patients/{patient_id}/risk-score")
def get_patient_risk_score(patient_id: str):

    try:
        result = predict_risk_for_patient(patient_id)

        if result is None:
            raise HTTPException(
                status_code=500,
                detail="Risk prediction returned None. Check model and patient features."
            )

        return result

    except HTTPException:
        raise

    except Exception as e:
        print("RISK API ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=f"Risk prediction failed: {str(e)}"
        )



# ============================================================
# RISK SCORES
# ============================================================

@app.get("/risk-scores")
def get_risk_scores():

    query = text("""
        SELECT
            "Id" AS patient_id,
            "BIRTHDATE",
            "DEATHDATE"
        FROM synthea_patients
        LIMIT 100
    """)

    with engine.connect() as conn:
        patients = conn.execute(query).mappings().all()

    results = []

    for patient in patients:

        birthdate = pd.to_datetime(
            patient["BIRTHDATE"],
            errors="coerce"
        )

        if patient["DEATHDATE"]:
            reference_date = pd.to_datetime(
                patient["DEATHDATE"],
                errors="coerce"
            )
        else:
            reference_date = pd.Timestamp(datetime.now())

        age = round(
            (reference_date - birthdate).days / 365.25,
            1
        )

        counts_query = text("""
            SELECT
                (SELECT COUNT(*)
                 FROM synthea_conditions
                 WHERE "PATIENT" = :pid),

                (SELECT COUNT(*)
                 FROM synthea_medications
                 WHERE "PATIENT" = :pid),

                (SELECT COUNT(*)
                 FROM synthea_allergies
                 WHERE "PATIENT" = :pid),

                (SELECT COUNT(*)
                 FROM synthea_encounters
                 WHERE "PATIENT" = :pid)
        """)

        with engine.connect() as conn:
            counts = conn.execute(
                counts_query,
                {"pid": patient["patient_id"]}
            ).fetchone()

        features = {
            "age": age,
            "conditions_count": counts[0],
            "medications_count": counts[1],
            "allergies_count": counts[2],
            "encounters_count": counts[3],
        }

        try:
            risk_result = predict_risk_for_patient(features)

            results.append({
                "patient_id": patient["patient_id"],
                **features,
                **risk_result
            })

        except FileNotFoundError:
            results.append({
                "patient_id": patient["patient_id"],
                "risk_score": None,
                "risk_percentage": None,
                "risk_level": "Model Not Trained",
                "risk_reasons": []
            })

    return {
        "total": len(results),
        "risk_scores": results
    }