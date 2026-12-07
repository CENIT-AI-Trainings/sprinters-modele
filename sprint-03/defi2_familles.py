# Défi 2 : comparer les familles (arbre ou voisins ?)
# Une fois, dans le terminal : pip install pandas scikit-learn
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler

df = pd.read_csv("aliments.csv")
X = df[["poids", "sucre", "eau"]]
y = df["etiquette"]

# 70 % pour apprendre, 30 % pour tester, toujours le même tirage
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)
print(len(X_train), "pour apprendre,", len(X_test), "pour tester")

# TODO 1 : entraîne un arbre (random_state=0) sur X_train, y_train
#   et affiche son score sur le test : arbre.score(X_test, y_test)
# TODO 2 : pareil avec KNeighborsClassifier(n_neighbors=3)
# TODO 3 : les voisins à l'échelle :
#   echelle = MinMaxScaler().fit(X_train)
#   puis echelle.transform(X_train) et echelle.transform(X_test)
# TODO 4 : pour chaque modèle, le score sur l'entraînement
#   à côté du score sur le test. Que veut dire l'écart ?
