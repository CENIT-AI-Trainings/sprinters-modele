# Chasse aux bugs : le filtre de la dev du club
# Elle veut les fruits de plus de 8 g de sucre et de moins de 1 kg,
# avec seulement leur nom et leur sucre. Attendu : 8 fruits, deux colonnes.
import pandas as pd

df = pd.read_csv("aliments.csv")
df[df["etiquette"] == "fruit"]
sucres = df[df["sucre"] > 8 and df["poids"] < 1000]
resultat = sucres["nom", "sucre"]
print(len(resultat), "fruits")
print(resultat)
