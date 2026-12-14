# -*- coding: utf-8 -*-
"""Rubriques du blog CEM : regroupe les étiquettes des articles en 5 sections.
Utilisé par scripts/nouvel-article.py pour ranger une nouvelle carte dans la bonne section."""
RUBRIQUES = [
    ("fiscalite", "Fiscalité", ["Fiscalité", "Stratégie fiscale"]),
    ("social", "Social & paie", ["Social", "Paie"]),
    ("entreprise", "Entreprise & gestion", ["Entreprise", "Création d'entreprise", "Juridique",
                                            "Comptabilité", "Pilotage", "Numérique"]),
    ("patrimoine", "Patrimoine & immobilier", ["Immobilier", "Patrimoine"]),
    ("cse", "CSE", ["CSE"]),
]
UNE = ["Recrutement", "Outil gratuit"]  # cartes « À la une », en tête de page

def rubrique(tag):
    for slug, titre, tags in RUBRIQUES:
        if tag in tags:
            return slug
    return "entreprise"
