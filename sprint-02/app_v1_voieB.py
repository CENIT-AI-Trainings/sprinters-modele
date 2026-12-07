# Défi 3 : mon app v1 · voie B (les résultats de mes équipes)
# Ce que tu suis est gardé dans suivis.json.
import json
import os

FICHIER = "suivis.json"


def charger():
    # TODO 1 : si le fichier existe, renvoie json.load(f)
    #          sinon, renvoie une liste vide
    ...


def sauver(equipes):
    # TODO 2 : with open(FICHIER, "w", encoding="utf-8") as f:
    #              json.dump(equipes, f, ensure_ascii=False, indent=2)
    ...


equipes = charger()
while True:
    choix = input("1 Ajouter · 2 Retirer · 3 Afficher · 4 Quitter : ")
    # TODO 3 : ajouter une équipe, sans doublon (« rabat » = « Rabat »)
    # TODO 4 : retirer une équipe, avec un message si elle n'y est pas
    # TODO 5 : afficher la liste, une équipe par ligne
    # après chaque changement : sauver(equipes)
    if choix == "4":
        break
