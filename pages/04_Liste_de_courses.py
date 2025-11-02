
# =============================
# pages/04_🧾_Liste_de_courses.py
from __future__ import annotations
import streamlit as st
import pandas as pd
from collections import defaultdict

st.set_page_config(page_title="Liste de courses", page_icon="🧾", layout="wide")
st.title("🧾 Liste de courses & budget")

if "plan_df" not in st.session_state:
    st.info("Génère d’abord un plan dans l’onglet **Plan de la semaine**.")
else:
    df: pd.DataFrame = st.session_state["plan_df"]

    # Agrège les quantités en grammes (ou unités pour œufs/tortilla)
    totals_g: dict[str, float] = defaultdict(float)
    for qty_str in df.get("Quantités", pd.Series([], dtype=str)):
        if not qty_str:
            continue
        parts = [p.strip() for p in str(qty_str).split(',') if p.strip()]
        for part in parts:
            # attendu: "ing: 123 g" ou "œufs: 2 g" (où g représente unités)
            if ':' in part:
                name, val = part.split(':', 1)
                name = name.strip().lower()
                num = ''.join(c for c in val if (c.isdigit() or c == '.'))
                if num:
                    totals_g[name] += float(num)

    shop = pd.DataFrame([
        {"Ingrédient": ing, "Quantité": (f"{v:.0f} g" if ing not in {"œufs","tortilla"} else f"{v:.0f} unité(s)")}
        for ing, v in sorted(totals_g.items())
    ])

    budget = float(df.get("price_eur", pd.Series([0]*len(df))).sum())
    st.metric("Estimation budget semaine (Paris)", f"{budget:.2f} €")
    st.dataframe(shop, use_container_width=True, hide_index=True)

# =============================

