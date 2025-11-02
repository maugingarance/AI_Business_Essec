
# =============================
# meal_mate/nutrition.py — Mifflin–St Jeor + facteurs d’activité
# =============================
from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Profile:
    sex: str  # 'H' ou 'F'
    age: int
    height_cm: float
    weight_kg: float
    activity: str  # 'Sédentaire','Léger','Modéré','Élevé','Très élevé'

ACTIVITY_FACTORS = {
    "Sédentaire": 1.2,
    "Léger": 1.375,
    "Modéré": 1.55,
    "Élevé": 1.725,
    "Très élevé": 1.9,
}


def rmr_mifflin(profile: Profile) -> float:
    w, h, a = profile.weight_kg, profile.height_cm, profile.age
    if profile.sex.upper().startswith('H'):
        return 10*w + 6.25*h - 5*a + 5
    else:
        return 10*w + 6.25*h - 5*a - 161


def tdee(profile: Profile) -> float:
    return rmr_mifflin(profile) * ACTIVITY_FACTORS.get(profile.activity, 1.55)


def daily_calorie_target(profile: Profile, program: str, kg_delta: float = 0.0, pace_kg_per_week: float | None = None) -> tuple[float, dict]:
    """Retourne (calories/jour, meta).
    program ∈ {'Perte','Gain','Maintenance'}.
    - Perte : déficit par défaut ≈ 600 kcal/j (NICE/NHS), borné 500–750; possible conversion rythme → déficit via ~7700 kcal/kg.
    - Gain : +5–15% de TDEE (ou ≥200 kcal/j mini) ; rythme optionnel en surplus kcal/j.
    - Garde-fous : plancher 1200 (F) / 1500 (H).
    """
    maint = tdee(profile)
    meta = {"maintenance": maint}

    if program == 'Maintenance':
        target = maint
    elif program == 'Perte':
        if pace_kg_per_week and pace_kg_per_week > 0:
            deficit = pace_kg_per_week * 7700 / 7  # règle ~3500 kcal/lb
            deficit = max(500, min(deficit, 750))
        else:
            deficit = 600
        target = max(maint - deficit, 1200 if profile.sex.upper().startswith('F') else 1500)
        meta.update({"deficit": deficit})
    else:  # Gain
        if pace_kg_per_week and pace_kg_per_week > 0:
            surplus = pace_kg_per_week * 7700 / 7
            surplus = max(200, min(surplus, 0.15*maint))
        else:
            surplus = max(0.05*maint, 200)
            surplus = min(surplus, 0.15*maint)
        target = maint + surplus
        meta.update({"surplus": surplus})

    return round(target, 0), meta
