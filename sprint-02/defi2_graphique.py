# Défi 2 : la semaine en graphique
# Une fois, dans le terminal : pip install requests matplotlib
import requests
import matplotlib
matplotlib.use("Agg")     # Codespace : pas de fenêtre, on enregistre une image
import matplotlib.pyplot as plt

VOIE = "A"   # "A" : la météo de la semaine · "B" : les buts de la semaine


def semaine_meteo(lat, lon):
    params = {"latitude": lat, "longitude": lon,
              "daily": "temperature_2m_max", "timezone": "auto"}
    data = requests.get("https://api.open-meteo.com/v1/forecast",
                        params=params, timeout=5).json()
    return data["daily"]["time"], data["daily"]["temperature_2m_max"]


def semaine_scores():
    jours = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"]
    buts = [2, 0, 3, 1, 4, 1, 2]       # les buts de ton équipe
    return jours, buts


if VOIE == "A":
    jours, valeurs = semaine_meteo(34.02, -6.83)      # Rabat
else:
    jours, valeurs = semaine_scores()

# TODO 1 : trace : plt.plot(jours, valeurs) en voie A, plt.bar en voie B
# TODO 2 : plt.title, plt.xlabel, plt.ylabel, et une légende
# TODO 3 : plt.savefig("semaine.png"), puis ouvre semaine.png dans VS Code
# TODO 4 : la valeur extrême et son jour, la tendance
#   (moyenne des 3 derniers jours contre celle des 3 premiers),
#   dans le terminal et sur le graphique (plt.annotate)
