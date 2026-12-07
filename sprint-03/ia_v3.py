# Défi 3 : mon IA de dessins · v3 (évaluée sur des dessins jamais vus)
# Une fois, dans le terminal : pip install pandas scikit-learn
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

cases = ["p%d" % i for i in range(25)]
etiquettes = ["rond", "croix", "trait"]
appris = pd.read_csv("dessins_mini.csv")      # 30 dessins pour apprendre
neufs = pd.read_csv("dessins_test.csv")       # 12 dessins jamais vus


def dessine(ligne):
    # 25 nombres -> 5 lignes de . et #
    cs = "".join("#" if ligne[c] == 1 else "." for c in cases)
    return [cs[i:i + 5] for i in range(0, 25, 5)]


# TODO 1 : entraîne l'arbre de ta v2 sur appris (X = les cases, y = etiquette)
# TODO 2 : predit = arbre.predict(neufs[cases]), puis le score :
#   accuracy_score(neufs["etiquette"], predit), et le score sur appris
# TODO 3 : confusion_matrix(neufs["etiquette"], predit, labels=etiquettes)
#   et, pour chaque dessin raté : sa grille (dessine), la vraie étiquette, la réponse
# TODO 4 : regarde les dessins ratés, puis ajoute à appris 3 traits couchés
#   dans le bas de la grille (jamais les dessins de neufs eux-mêmes !),
#   réentraîne et compare le score. Essaie aussi 3 traits en haut : que se passe-t-il ?
