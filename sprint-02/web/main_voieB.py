# Ton app en page web · voie B (les résultats de mes équipes)
# Le code de ta v3, avec trois changements :
#   open_url au lieu de requests · des boutons au lieu du menu · display au lieu de print
# Enregistre ce fichier sous le nom main.py, à côté de index.html et de suivis.json.
import csv
import io
import json
from urllib.parse import urlencode

import matplotlib.pyplot as plt
from pyodide.http import open_url
from pyscript import display, document, when

METEO = "https://api.open-meteo.com/v1/forecast"
GEO = "https://geocoding-api.open-meteo.com/v1/search"
PANNE = "Le service météo ne répond pas. Réessaie plus tard."


def lire(url, params=None):
    if params:
        url = url + "?" + urlencode(params)
    return json.loads(open_url(url).read())


def charger():
    # Ta liste vient de suivis.json, dans le même dossier que la page.
    try:
        donnees = lire("suivis.json")
    except Exception:
        return []
    return [d if isinstance(d, str) else d["nom"] for d in donnees]


def ecrire(texte):
    document.querySelector("#sortie").innerText = texte


def coordonnees(nom):
    # TODO 1 : comme en v3 :
    #   data = lire(GEO, {"name": nom, "count": 1, "language": "fr"})
    #   (latitude, longitude), ou None si "results" n'est pas dans data
    ...


def meteo_actuelle(nom):
    # TODO 2 : comme en v3 : "Rabat : 11.2 °C · vent 4.8 km/h"
    #   avec lire(METEO, {...}) au lieu de requests.get
    # TODO 4 : try / except Exception -> PANNE
    ...


def graphique_buts(equipes):
    # TODO 3 : comme en v3, mais :
    #   le CSV se lit avec csv.DictReader(io.StringIO(open_url("matchs_propres.csv").read()))
    #   et on renvoie la figure (fig = plt.figure() ... return fig) au lieu de savefig
    ...


document.querySelector("#titre").innerText = "Les résultats de mes équipes"
document.querySelector("#ville").placeholder = "La ville du stade"
document.querySelector("#btn-direct").innerText = "Météo du match"
document.querySelector("#btn-graph").innerText = "Graphique des buts"
document.querySelector("#etat").innerText = "Prêt. Équipes suivies : " + ", ".join(charger())


@when("click", "#btn-direct")
def bouton_direct(event):
    nom = document.querySelector("#ville").value.strip().title()
    if not nom:
        ecrire("Tape d'abord la ville du stade.")
        return
    ecrire(meteo_actuelle(nom))


@when("click", "#btn-graph")
def bouton_graphique(event):
    resultat = graphique_buts(charger())
    if isinstance(resultat, str):
        ecrire(resultat)
    else:
        display(resultat, target="graphique", append=False)
        ecrire("Graphique des buts ci-dessous.")
