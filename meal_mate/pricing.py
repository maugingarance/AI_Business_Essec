# =============================
# meal_mate/pricing.py — estimation €/portion (Paris 2025)
from __future__ import annotations
from typing import Dict

# Prix indicatifs moyens à Paris (€/kg) ou à l'unité
BASE_PRICES_EUR_PER_KG: Dict[str, float] = {
    "poulet": 12.0, "boeuf": 19.0, "riz": 2.0, "pâtes": 2.0, "quinoa": 6.0,
    "lentilles": 3.0, "pois chiches": 3.0, "avocat": 6.0, "tomates": 3.5,
    "courgettes": 2.5, "carottes": 2.0, "brocoli": 3.0, "poivrons": 4.0,
    "chou-fleur": 3.0, "oignons": 1.5, "lait d'amande": 2.0, "fromage": 16.0,
    "crème": 4.0, "tofu": 8.0, "tempeh": 12.0, "pain": 3.5, "noix": 16.0,
}
UNIT_PRICE_EUR: Dict[str, float] = {"œufs": 0.35, "tortilla": 0.6}


def price_from_quantities(qty_g: dict[str, float]) -> float:
    total = 0.0
    for name, grams in (qty_g or {}).items():
        key = name.lower().strip()
        if key in UNIT_PRICE_EUR:
            total += UNIT_PRICE_EUR[key] * grams  # ici grams = unités pour ces items
        else:
            price_kg = BASE_PRICES_EUR_PER_KG.get(key)
            if price_kg:
                total += price_kg * (grams / 1000.0)
    return round(total, 2)

# =============================