# =============================
# pages/02_👤_Profil_et_Objectifs.py
# =============================
from __future__ import annotations
import streamlit as st
from meal_mate.nutrition import Profile, daily_calorie_target, ACTIVITY_FACTORS
from meal_mate.storage import save_json, load_json

st.set_page_config(page_title="Profil & Objectifs", page_icon="👤", layout="wide")
st.title("👤 Profil & Objectifs")

col1, col2 = st.columns([1,1])
with col1:
    sex = st.selectbox("Sexe", ["Homme","Femme"])
    age = st.number_input("Âge", 14, 100, 26)
    height_cm = st.number_input("Taille (cm)", 120, 220, 175)
    weight_kg = st.number_input("Poids (kg)", 30.0, 250.0, 70.0, step=0.5)
    activity = st.selectbox("Niveau d'activité", list(ACTIVITY_FACTORS.keys()), index=2)

with col2:
    program = st.selectbox("Programme", ["Perte","Gain","Maintenance"])
    kg_delta = st.number_input("Objectif total (kg à perdre/à gagner)", -50.0, 50.0, 0.0, step=0.5)
    pace = st.number_input("Rythme (kg/semaine)", 0.0, 2.0, 0.5, step=0.1)

profile = Profile(sex=sex[0], age=int(age), height_cm=float(height_cm), weight_kg=float(weight_kg), activity=activity)
calories, meta = daily_calorie_target(profile, program, kg_delta, pace)

st.metric("Calories/jour cible", f"{int(calories)} kcal", help=f"Maintenance ≈ {int(meta['maintenance'])} kcal")

if st.button("💾 Sauver ce profil"):
    save_json("current_profile", {"sex": sex, "age": int(age), "height_cm": float(height_cm), "weight_kg": float(weight_kg), "activity": activity, "program": program, "kg_delta": kg_delta, "pace": pace, "target_kcal": calories})
    st.success("Profil enregistré !")

st.caption("Estimation via Mifflin–St Jeor + facteur d’activité ; déficit typique ~600 kcal/j en perte, surplus 5–15% en gain.")
