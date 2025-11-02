
# =============================
# meal_mate/catalogue.py
from __future__ import annotations
import json
import unicodedata
from pathlib import Path
from typing import List, Dict

# Recettes avec quantités par portion (grammes) et macros "base" par portion
RECIPES: List[Dict] = [
    # --- OMNIVORE ---
    {"name":"Poulet riz et légumes","diet":"Omnivore","goal":"Énergie",
     "ingredients":["poulet","riz","brocoli"],
     "ingredients_g":{"poulet":150,"riz":75,"brocoli":200},
     "kcal":550,"protein_g":38,"carbs_g":60,"fat_g":15,
     "time_min":25,
     "instructions":"Cuire le riz. Saisir le poulet, ajouter brocoli vapeur. Assaisonner.",
     "price_eur":3.5},
    {"name":"Boeuf poêlé et quinoa","diet":"Omnivore","goal":"Prise de muscle",
     "ingredients":["boeuf","quinoa","poivrons"],
     "ingredients_g":{"boeuf":150,"quinoa":70,"poivrons":150},
     "kcal":640,"protein_g":45,"carbs_g":55,"fat_g":22,"time_min":30,
     "instructions":"Cuire le quinoa. Poêler le boeuf émincé, ajouter poivrons.",
     "price_eur":4.2},
    {"name":"Soupe poulet-légumes légère","diet":"Omnivore","goal":"Perte de poids",
     "ingredients":["poulet","carottes","courgettes","oignons"],
     "ingredients_g":{"poulet":120,"carottes":180,"courgettes":200,"oignons":60},
     "kcal":320,"protein_g":30,"carbs_g":22,"fat_g":10,"time_min":30,
     "instructions":"Mijoter légumes dans bouillon, ajouter poulet effiloché.",
     "price_eur":2.0},
    # --- VEGETARIEN ---
    {"name":"Omelette épinards-poivrons","diet":"Végétarien","goal":"Prise de muscle",
     "ingredients":["œufs","épinards","poivrons"],
     "ingredients_g":{"œufs":2,"épinards":120,"poivrons":120},
     "kcal":430,"protein_g":28,"carbs_g":10,"fat_g":30,"time_min":12,
     "instructions":"Battre œufs, cuire avec épinards et poivrons.","price_eur":1.9},
    {"name":"Salade quinoa, avocat et tomates","diet":"Végétarien","goal":"Énergie",
     "ingredients":["quinoa","avocat","tomates"],
     "ingredients_g":{"quinoa":70,"avocat":150,"tomates":180},
     "kcal":520,"protein_g":14,"carbs_g":60,"fat_g":24,"time_min":15,
     "instructions":"Cuire le quinoa, mélanger avec dés d'avocat et tomates.","price_eur":3.2},
    # --- VEGAN ---
    {"name":"Tofu sauté brocoli-poivrons","diet":"Vegan","goal":"Prise de muscle",
     "ingredients":["tofu","brocoli","poivrons"],
     "ingredients_g":{"tofu":150,"brocoli":200,"poivrons":150},
     "kcal":480,"protein_g":32,"carbs_g":28,"fat_g":22,"time_min":18,
     "instructions":"Saisir tofu en cubes, ajouter brocoli et poivrons.","price_eur":2.6},
    {"name":"Buddha bowl lentilles","diet":"Vegan","goal":"Énergie",
     "ingredients":["lentilles","carottes","betterave","quinoa"],
     "ingredients_g":{"lentilles":100,"carottes":150,"betterave":150,"quinoa":60},
     "kcal":560,"protein_g":24,"carbs_g":80,"fat_g":10,"time_min":25,
     "instructions":"Cuire lentilles et quinoa, assembler avec légumes.","price_eur":2.4},
    # --- VÉGÉTALIEN ---
    {"name":"Curry légumes et tofu","diet":"Végétalien","goal":"Prise de muscle",
     "ingredients":["tofu","carottes","pois chiches"],
     "ingredients_g":{"tofu":150,"carottes":150,"pois chiches":120},
     "kcal":540,"protein_g":30,"carbs_g":55,"fat_g":18,"time_min":25,
     "instructions":"Rissoler tofu, ajouter légumes et lait végétal/curry.","price_eur":2.8},
    {"name":"Soupe tomates-lentilles","diet":"Végétalien","goal":"Perte de poids",
     "ingredients":["tomates","lentilles","carottes"],
     "ingredients_g":{"tomates":250,"lentilles":90,"carottes":150},
     "kcal":340,"protein_g":18,"carbs_g":48,"fat_g":6,"time_min":30,
     "instructions":"Cuire lentilles dans coulis de tomates avec carottes.","price_eur":1.8},
]

def normalize(text: str) -> str:
    return unicodedata.normalize('NFKD', text).encode('ASCII','ignore').decode('ASCII').strip().lower()


def load_catalog() -> List[Dict]:
    p = Path('.meal_mate/recipes.json')
    if p.exists():
        try:
            data = json.loads(p.read_text(encoding='utf-8'))
            if isinstance(data, list) and all(isinstance(x, dict) for x in data):
                return data
        except Exception:
            pass
    return RECIPES

# =============================