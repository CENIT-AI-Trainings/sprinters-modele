# Défi 1 : la météo de ma ville
# Une fois, dans le terminal : pip install requests
import requests

URL = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 34.02, "longitude": -6.83,
          "current": "temperature_2m,wind_speed_10m"}

reponse = requests.get(URL, params=params, timeout=5)
data = reponse.json()
print(data)   # la règle : on regarde la réponse avant de la lire

# TODO 1 : trouve dans data la température actuelle
# TODO 2 : trouve la vitesse du vent
# TODO 3 : affiche  Rabat : 11.2 °C · vent 4.8 km/h
# TODO 4 : une ville tapée avec input(), et ses coordonnées
#   par le géocodage : https://geocoding-api.open-meteo.com/v1/search
#   avec params name=ville, count=1, language="fr"
# TODO 5 : un conseil (moins de 15 °C : « prends un pull »),
#   et la comparaison avec une 2e ville
