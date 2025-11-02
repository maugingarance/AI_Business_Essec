# =============================
# meal_mate/core.py — logique de planification (scaling des portions)
from __future__ import annotations
import random
import pandas as pd
from typing import List, Dict, Tuple
from .catalogue import normalize
from .pricing import price_from_quantities

ALL_DIETS = ["Omnivore","Végétarien","Vegan","Végétalien"]
ALL_GOALS = ["Perte de poids","Prise de muscle","Énergie"]

GLUTEN_KEYS = {"pain","pâte","pâtes","semoule","couscous","farine","blé","tortilla"}
LACTOSE_KEYS = {"lait","crème","fromage","yaourt","beurre"}


def _is_free(ings: list[str], keys: set[str]) -> bool:
    n = {normalize(i) for i in ings}
    for token in n:
        for k in keys:
            if k in token:
                return False
    return True


def filter_recipes(recipes: List[Dict], diet: str, goal: str, excluded: set[str], need_sg: bool, need_sl: bool) -> List[Dict]:
    base = [r for r in recipes if normalize(r.get("goal","")) == normalize(goal) and (normalize(r.get("diet","")) == normalize(diet) or normalize(diet)=="omnivore")]
    out: List[Dict] = []
    for r in base:
        ings = r.get("ingredients", [])
        if need_sg and not _is_free(ings, GLUTEN_KEYS):
            continue
        if need_sl and not _is_free(ings, LACTOSE_KEYS):
            continue
        if excluded:
            nings = {normalize(x) for x in ings}
            if not nings.isdisjoint({normalize(a) for a in excluded}):
                continue
        out.append(r)
    return out


def scale_recipe(rec: Dict, target_kcal_per_meal: float) -> Dict:
    base_kcal = float(rec.get("kcal", 0) or 0)
    factor = 1.0
    if base_kcal > 0 and target_kcal_per_meal:
        factor = target_kcal_per_meal / base_kcal
        factor = max(0.7, min(factor, 1.6))  # garde-fous
    out = rec.copy()
    out["portion_factor"] = round(factor, 2)
    # scale macros
    for k in ("kcal","protein_g","carbs_g","fat_g"):
        if k in out and out[k] is not None:
            out[k] = round(float(out[k]) * factor, 1)
    # scale quantities
    qty = {k: float(v) * factor for k, v in (rec.get("ingredients_g") or {}).items()}
    out["ingredients_g_scaled"] = qty
    # recompute price if not fixed
    out["price_eur"] = price_from_quantities(qty)
    return out


def generate_plan(recipes: List[Dict], diet: str, goal: str, allergies: List[str], meals_per_day: int, days: int, allow_repeats: bool, need_sg: bool, need_sl: bool, target_kcal_per_meal: float | None = None, seed: int | None = None) -> Tuple[pd.DataFrame, list[str]]:
    rng = random.Random(seed)
    excluded = {a for a in (allergies or []) if normalize(a) != "none" and a.strip()}
    per_slot = filter_recipes(recipes, diet, goal, excluded, need_sg, need_sl)
    fallback = filter_recipes(recipes, diet, goal, set(), need_sg, need_sl)

    plan: List[Dict] = []
    used_names: list[str] = []
    total_slots = meals_per_day * days

    pool = per_slot.copy()
    if not allow_repeats and per_slot:
        while len(pool) < total_slots:
            pool += per_slot
        rng.shuffle(pool)

    idx = 0
    for day in range(1, days + 1):
        for meal in range(1, meals_per_day + 1):
            if per_slot:
                chosen = rng.choice(per_slot) if allow_repeats else pool[idx % len(pool)]; idx += (0 if allow_repeats else 1)
            elif fallback:
                chosen = rng.choice(fallback)
                chosen = {**chosen, "name": chosen["name"] + " (⚠️ allergène possible)"}
            else:
                plan.append({"Jour": day, "Repas": meal, "Recette": "Aucune recette disponible", "Ingrédients": ""})
                continue

            scaled = scale_recipe(chosen, target_kcal_per_meal or 0)
            used_names.append(scaled["name"])
            qty = scaled.get("ingredients_g_scaled", {})
            qty_str = ", ".join([f"{k}: {int(v)} g" for k, v in qty.items()]) if qty else ", ".join(chosen.get("ingredients", []))

            row = {
                "Jour": day,
                "Repas": meal,
                "Recette": scaled.get("name"),
                "Ingrédients": ", ".join(chosen.get("ingredients", [])),
                "Quantités": qty_str,
                "portion_factor": scaled.get("portion_factor", 1.0),
                "kcal": float(scaled.get("kcal", 0) or 0),
                "protein_g": float(scaled.get("protein_g", 0) or 0),
                "carbs_g": float(scaled.get("carbs_g", 0) or 0),
                "fat_g": float(scaled.get("fat_g", 0) or 0),
                "time_min": int(float(scaled.get("time_min", 15) or 15)),
                "price_eur": float(scaled.get("price_eur", 0) or 0),
                "instructions": scaled.get("instructions", ""),
            }
            plan.append(row)

    df = pd.DataFrame(plan)
    return df, used_names

# =============================
