# Chasse aux bugs : l'API qui ne répond pas
# La dev du club veut la température de Rabat,
# et un message clair si le service ne répond pas.
import requests

SERVICE = "https://api.open-meteo.com/v1/forecast"
# Pour simuler Internet coupé, remplace la ligne du dessus par :
# SERVICE = "https://api.open-meteo.invalid/v1/forecast"

params = {"latitude": 34.02, "longitude": -6.83, "current": "temperature2m"}
reponse = requests.get(SERVICE, params=params, timeout=5)
data = reponse.json()
temp = data["current"]["temperature_2m"]
print("Rabat : " + temp + " °C")
