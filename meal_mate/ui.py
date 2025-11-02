# =============================
# meal_mate/ui.py — composants visuels
# =============================
from __future__ import annotations
import streamlit as st
from fpdf import FPDF
import pandas as pd
from typing import List


def pills(items: List[str]):
    if not items:
        return
    st.markdown(
        """
        <style>
        .pill {display:inline-block;padding:6px 10px;border-radius:999px;border:1px solid #e6e6e6;margin:2px;font-size:12px}
        .card {border:1px solid #eee;border-radius:16px;padding:14px;margin-bottom:10px;box-shadow:0 1px 6px rgba(0,0,0,.04)}
        .muted {color:#6b7280;font-size:12px}
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.write(" ".join([f"<span class='pill'>{i}</span>" for i in items]), unsafe_allow_html=True)


def export_pdf(df: pd.DataFrame) -> bytes:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(0, 10, txt="MealMate — Plan de repas", ln=True)
    for day, g in df.groupby("Jour"):
        pdf.set_font("Arial", style='B', size=12)
        pdf.cell(0, 8, txt=f"Jour {int(day)}", ln=True)
        pdf.set_font("Arial", size=11)
        for row in g.itertuples(index=False):
            pdf.multi_cell(0, 6, txt=f"Repas {int(row.Repas)} — {row.Recette} : {row.Ingrédients}")
    return bytes(pdf.output(dest='S').encode('latin1'))