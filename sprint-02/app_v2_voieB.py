# Défi 3 : mon app v2 · voie B (les résultats de mes équipes)
# Ta v1 réécrite avec une classe. Toujours gardée dans suivis.json.
import json
import os

FICHIER = "suivis.json"


class Equipe:
    def __init__(self, nom, favorite=False):
        # TODO 1 : range nom et favorite dans self
        ...

    def ligne(self):
        # TODO 2 : renvoie "- Rabat", ou "- Rabat (favorite)"
        ...

    def vers_dict(self):
        return {"nom": self.nom, "favorite": self.favorite}


def charger():
    # TODO 3 : json.load, puis un objet Equipe par dictionnaire :
    #          Equipe(d["nom"], d["favorite"])
    ...


def sauver(equipes):
    # TODO 4 : une liste de dictionnaires (vers_dict), puis json.dump
    ...


# TODO 5 : reprends le menu de ta v1, avec des objets Equipe
