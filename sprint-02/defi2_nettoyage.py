# Défi 2 : nettoyer un fichier de matchs
# 12 matchs inventés, mal remplis. Nettoie avant de calculer.
import csv

propres = []
deja_vues = []
corrections = {"vides": 0, "doublons": 0, "noms": 0, "mots": 0, "impossibles": 0}

with open("defi2_matchs_sales.csv", newline="", encoding="utf-8") as f:
    lecteur = csv.reader(f)
    next(lecteur)  # saute la ligne d'en-tête
    for ligne in lecteur:
        match, equipe, buts = ligne
        # TODO 1 : une case vide -> on saute la ligne (et on compte)
        # TODO 2 : une ligne déjà vue -> doublon, on saute (et on compte)
        # TODO 3 : le nom d'équipe : equipe.strip().capitalize()
        # TODO 4 : "deux" -> 2, puis int(buts)
        # TODO 5 : un score impossible (< 0 ou > 20) -> on saute
        propres.append([match, equipe, buts])

print("Lignes propres :", len(propres))
print("Corrections :", corrections)
# TODO 6 : le total de buts de chaque équipe
