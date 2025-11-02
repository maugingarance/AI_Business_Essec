# =============================
# pages/01_🏠_Accueil.py
# =============================
from __future__ import annotations
import streamlit as st
st.set_page_config(page_title="MealMate — Accueil", page_icon="🏠", layout="wide")
st.title("🏠 Bienvenue sur MealMate")
st.subheader("Ton compagnon pour planifier des repas adaptés et délicieux ✨")

st.markdown(
    """
    **Comment ça marche ?**
    1. Renseigne ton **profil** (âge, taille, poids, activité) et ton **programme** (perdre/prendre/maintenir).
    2. MealMate calcule tes **calories quotidiennes**.
    3. Choisis ton **régime** (Omnivore, Végétarien, Vegan, Végétalien) et **spécifies** tes besoins.
    4. Génère un **plan de la semaine** avec des recettes simples : **kcal**, **protéines/glucides/lipides**, **temps**, **consignes**, **coût**.
    5. Télécharge la **liste de courses** avec l'**estimation du budget** (Paris).
    6. Suis un **bilan de long terme** et reste motivé(e) 💪

    Avance à ton rythme, vise la régularité, adapte les portions à ta faim.
    """
)

st.success("Tu es déjà en train d’agir pour ta santé. On y va ! 🥗")
