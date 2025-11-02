# =============================
# pages/05_📈_Bilan_long_terme.py
from __future__ import annotations
import streamlit as st
import pandas as pd
from datetime import datetime
from meal_mate.storage import load_json, save_json

st.set_page_config(page_title="Bilan long terme", page_icon="📈", layout="wide")
st.title("📈 Bilan long terme")

profile = load_json("current_profile", default=None)
if not profile:
    st.info("Renseigne ton **Profil & Objectifs** d’abord.")
else:
    st.markdown(f"**Objectif** : {profile['program']} {abs(profile['kg_delta'])} kg · Rythme {profile['pace']} kg/sem · Cible {int(profile['target_kcal'])} kcal/j")
    st.markdown(
        """
        **Plan d’action**
        - Viser 80–90% d’adhérence à la cible calorique.
        - Prioriser protéines (~1.6–2.2 g/kg/j), fruits & légumes, repas récurrents simples.
        - Ajuster chaque semaine selon l’évolution du poids (±0.2–0.5 kg).
        - Rappels motivationnels : tu avances, même lentement 💚
        """
    )

    log = load_json("progress_log", default=[])
    with st.form("progress"):
        w = st.number_input("Poids actuel (kg)", 30.0, 250.0, step=0.1)
        submitted = st.form_submit_button("Ajouter une entrée")
        if submitted:
            today = datetime.now().date().isoformat()
            log.append({"date": today, "poids": float(w)})
            save_json("progress_log", log)
            st.success(f"Entrée ajoutée pour le {today} !")

    if log:
        df = pd.DataFrame(log)
        df = df.sort_values("date")
        st.subheader("Historique")
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.subheader("Courbe de poids")
        st.line_chart(df.set_index("date")["poids"], use_container_width=True)


