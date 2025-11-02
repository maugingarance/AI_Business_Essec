# pages/03_🍽️_Plan_de_la_semaine.py
from __future__ import annotations
import streamlit as st
import pandas as pd
from meal_mate.catalogue import load_catalog
from meal_mate.core import generate_plan, ALL_DIETS
from meal_mate.storage import load_json
from meal_mate.ui import pills

st.set_page_config(page_title="Plan de la semaine", page_icon="🍽️", layout="wide")
st.title("🍽️ Plan de la semaine")

profile = load_json("current_profile", default=None)
if not profile:
    st.warning("Commence par définir ton profil dans l’onglet **Profil & Objectifs**.")

catalog = load_catalog()
all_ingredients = sorted({ing for r in catalog for ing in r.get("ingredients", [])})

with st.sidebar:
    diet = st.selectbox("Régime", ALL_DIETS)
    sans_gluten = st.toggle("Sans gluten", False)
    sans_lactose = st.toggle("Sans lactose", False)
    allergies_sel = st.multiselect("Allergies / exclusions", all_ingredients)
    free = st.text_input("+ libre (virgules)")
    extra = [x.strip() for x in free.split(',') if x.strip()]
    allergies = list({*allergies_sel, *extra}) or ["none"]

    c1, c2 = st.columns(2)
    meals_per_day = c1.number_input("Repas/jour", 1, 5, 3)
    days = c2.number_input("Jours", 1, 7, 7)
    allow_repeats = st.toggle("Autoriser répétitions", False)

    seed_opt = st.text_input("Graine (optionnel)")
    seed = int(seed_opt) if seed_opt.isdigit() else None

    target_kcal_per_meal = None
    if profile and profile.get("target_kcal"):
        target_kcal_per_meal = float(profile["target_kcal"]) / float(meals_per_day)
        st.caption(f"Cible ≈ {int(target_kcal_per_meal)} kcal par repas")

    go = st.button("✨ Générer")

if go:
    goal_map = {"Perte": "Perte de poids", "Gain": "Prise de muscle", "Maintenance": "Énergie"}
    df, used = generate_plan(
        recipes=catalog,
        diet=diet,
        goal=goal_map.get(profile.get("program", "Maintenance"), "Énergie") if profile else "Énergie",
        allergies=allergies,
        meals_per_day=int(meals_per_day),
        days=int(days),
        allow_repeats=allow_repeats,
        need_sg=sans_gluten,
        need_sl=sans_lactose,
        target_kcal_per_meal=target_kcal_per_meal,
        seed=seed,
    )
    st.session_state["plan_df"] = df

if "plan_df" in st.session_state:
    df: pd.DataFrame = st.session_state["plan_df"].copy()

    # Récap objectifs vs réalité (par jour)
    if profile and "kcal" in df.columns:
        target = float(profile.get("target_kcal", 0))
        if target:
            daily = df.groupby("Jour")["kcal"].sum().rename("Total kcal")
            cols = st.columns(min(4, len(daily)))
            for i, (d, val) in enumerate(daily.items()):
                delta = int(val - target)
                cols[i % len(cols)].metric(f"Jour {int(d)}", f"{int(val)} kcal", delta=f"{delta:+d} kcal")
            st.caption(f"Cible quotidienne ~ {int(target)} kcal")

    # Cartes par jour/repas (avec quantités, macros, temps, coût, consignes)
    for day, g in df.groupby("Jour"):
        st.markdown(f"### Jour {int(day)}")
        for row in g.itertuples(index=False):
            with st.container(border=True):
                st.markdown(f"**Repas {int(row.Repas)} — {row.Recette}**")
                ings = [x.strip() for x in str(row.Ingrédients).split(',') if str(row.Ingrédients) and x.strip()]
                pills(ings)
                if hasattr(row, "Quantités"):
                    st.caption(f"Quantités : {getattr(row,'Quantités','')}  ·  Facteur portion ×{getattr(row,'portion_factor',1.0)}")
                cols = st.columns(5)
                cols[0].metric("kcal", int(getattr(row, "kcal", 0)))
                cols[1].metric("Protéines", f"{int(getattr(row, 'protein_g', 0))} g")
                cols[2].metric("Glucides", f"{int(getattr(row, 'carbs_g', 0))} g")
                cols[3].metric("Lipides", f"{int(getattr(row, 'fat_g', 0))} g")
                cols[4].metric("⏱️", f"{int(getattr(row, 'time_min', 15))} min")
                st.caption(f"💶 ~{getattr(row, 'price_eur', 0):.2f} € / portion")
                if getattr(row, 'instructions', ''):
                    with st.expander("Consignes"):
                        st.write(getattr(row, 'instructions'))
