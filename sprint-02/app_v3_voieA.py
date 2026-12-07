# Défi 3 : mon app v3 · voie A (la météo de mes villes)
# Ta v2 + des données en direct + un graphique
# + un message clair si Internet ne répond pas.
# Une fois, dans le terminal : pip install requests matplotlib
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


class Ville:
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
            liste.append(Ville(d))
        else:
            liste.append(Ville(d["nom"], d["favorite"]))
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


def graphique_semaine(nom):
    # TODO 3 : les maximales des 7 jours (daily=temperature_2m_max,
    #   timezone="auto") en courbe, avec titre, axes et légende,
    #   enregistrée dans "semaine_" + nom + ".png". Renvoie un message.
    ...


villes = charger()
while True:
    choix = input("1 Ajouter · 2 Retirer · 3 Afficher · 4 Favorite · "
                  "5 Météo en direct · 6 Graphique · 7 Quitter : ")
    if choix in ("1", "2", "4"):
        nom = input("Quelle ville ? ").strip().title()
        x = trouver(villes, nom)
        if choix == "1" and x is None:
            villes.append(Ville(nom))
            print(nom, "ajoutée.")
        elif choix == "1":
            print("Déjà suivie.")
        elif x is None:
            print(nom, "n'est pas dans ta liste.")
        elif choix == "2":
            villes.remove(x)
            print(nom, "retirée.")
        else:
            x.favorite = not x.favorite
            print(nom, "favorite :", x.favorite)
        sauver(villes)
    elif choix == "3":
        if not villes:
            print("Rien de suivi pour l'instant.")
        for x in villes:
            print(x.ligne())
    elif choix == "5":
        for x in villes:
            print(meteo_actuelle(x.nom))
    elif choix == "6":
        print(graphique_semaine(input("Quelle ville ? ").strip().title()))
    elif choix == "7":
        break
    else:
        print("Tape un chiffre de 1 à 7.")
