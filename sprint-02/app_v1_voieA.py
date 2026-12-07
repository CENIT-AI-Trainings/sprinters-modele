# Défi 3 : mon app v1 · voie A (la météo de mes villes)
# Ce que tu suis est gardé dans suivis.json.
import json
import os

FICHIER = "suivis.json"


def charger():
    # TODO 1 : si le fichier existe, renvoie json.load(f)
    #          sinon, renvoie une liste vide
    ...


def sauver(villes):
    # TODO 2 : with open(FICHIER, "w", encoding="utf-8") as f:
    #              json.dump(villes, f, ensure_ascii=False, indent=2)
    ...


villes = charger()
while True:
    choix = input("1 Ajouter · 2 Retirer · 3 Afficher · 4 Quitter : ")
    # TODO 3 : ajouter une ville, sans doublon (« rabat » = « Rabat »)
    # TODO 4 : retirer une ville, avec un message si elle n'y est pas
    # TODO 5 : afficher la liste, une ville par ligne
    # après chaque changement : sauver(villes)
    if choix == "4":
        break
