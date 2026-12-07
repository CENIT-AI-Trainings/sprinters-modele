# Défi 3 : mon app v3 · voie B (les résultats de mes équipes)
# Ta v2 + des données en direct + un graphique
# + un message clair si Internet ne répond pas.
# Une fois, dans le terminal : pip install requests matplotlib
import csv
import json
import os
import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FICHIER = "suivis.json"
METEO = "https://api.open-meteo.com/v1/forecast"
GEO = "https://geocoding-api.open-meteo.com/v1/search"
PANNE = "Le service météo ne répond pas. Réessaie plus tard."


class Equipe:
    def __init__(self, nom, favorite=False):
        self.nom = nom
        self.favorite = favorite

    def ligne(self):
        if self.favorite:
            return "- " + self.nom + " (favorite)"
        return "- " + self.nom

    def vers_dict(self):
        return {"nom": self.nom, "favorite": self.favorite}


def charger():
    if not os.path.exists(FICHIER):
        return []
    with open(FICHIER, encoding="utf-8") as f:
        donnees = json.load(f)
    liste = []
    for d in donnees:
        if isinstance(d, str):              # le suivis.json de la v1
            liste.append(Equipe(d))
        else:
            liste.append(Equipe(d["nom"], d["favorite"]))
    return liste


def sauver(liste):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump([x.vers_dict() for x in liste], f, ensure_ascii=False, indent=2)


def trouver(liste, nom):
    for x in liste:
        if x.nom == nom:
            return x
    return None


def coordonnees(nom):
    # TODO 1 : le géocodage (GEO, params name, count=1, language="fr")
    #   renvoie (latitude, longitude), ou None si la ville est inconnue
    ...


def meteo_actuelle(nom):
    # TODO 2 : renvoie un texte  "Rabat : 11.2 °C · vent 4.8 km/h"
    #   (et "Ville inconnue : X" si coordonnees renvoie None)
    # TODO 4 : try / except requests.exceptions.RequestException
    #   -> renvoie PANNE au lieu de planter
    ...


def graphique_buts(equipes):
    # TODO 3 : lis matchs_propres.csv (colonnes match, equipe, buts),
    #   fais le total des buts de chaque équipe suivie, trace des barres
    #   avec titre, axes et légende, enregistre "buts.png". Renvoie un message.
    #   Si le fichier n'existe pas : un message clair, pas une erreur.
    ...


equipes = charger()
while True:
    choix = input("1 Ajouter · 2 Retirer · 3 Afficher · 4 Favorite · "
                  "5 Météo du match · 6 Graphique · 7 Quitter : ")
    if choix in ("1", "2", "4"):
        nom = input("Quelle équipe ? ").strip().title()
        x = trouver(equipes, nom)
        if choix == "1" and x is None:
            equipes.append(Equipe(nom))
            print(nom, "ajoutée.")
        elif choix == "1":
            print("Déjà suivie.")
        elif x is None:
            print(nom, "n'est pas dans ta liste.")
        elif choix == "2":
            equipes.remove(x)
            print(nom, "retirée.")
        else:
            x.favorite = not x.favorite
            print(nom, "favorite :", x.favorite)
        sauver(equipes)
    elif choix == "3":
        if not equipes:
            print("Rien de suivi pour l'instant.")
        for x in equipes:
            print(x.ligne())
    elif choix == "5":
        print(meteo_actuelle(input("Ville du stade ? ").strip().title()))
    elif choix == "6":
        print(graphique_buts(equipes))
    elif choix == "7":
        break
    else:
        print("Tape un chiffre de 1 à 7.")
