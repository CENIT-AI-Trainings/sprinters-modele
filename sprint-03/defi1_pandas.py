# Défi 1 : pandas en main
# Une fois, dans le terminal : pip install pandas scikit-learn
import pandas as pd

df = pd.read_csv("aliments.csv")

# TODO 1 : affiche les 5 premières lignes (head) et le nombre de lignes (len)
# TODO 2 : garde seulement les fruits : df[df["etiquette"] == "fruit"]
# TODO 3 : les aliments de plus de 8 g de sucre ET de moins de 200 g
#   deux conditions : (condition 1) & (condition 2), chacune entre parenthèses
# TODO 4 : garde seulement les colonnes utiles pour une IA :
#   poids, sucre, eau et etiquette   ->   df[["poids", "sucre", ...]]
# TODO 5 : le sucre moyen des fruits et des légumes (groupby + mean),
#   et le tableau trié du plus sucré au moins sucré (sort_values)
