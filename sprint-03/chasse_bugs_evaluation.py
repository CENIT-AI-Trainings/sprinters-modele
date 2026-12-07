# Chasse aux bugs : l'IA qui se note toute seule
# La dev du club garde 30 % des dessins pour tester son arbre.
# Attendu : son score sur ces dessins de test, et son nombre d'erreurs.
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("dessins_mini.csv")
X = df[["p%d" % i for i in range(25)]]
y = df["etiquette"]
X_train, y_train, X_test, y_test = train_test_split(X, y, test_size=0.3, random_state=0)
arbre = DecisionTreeClassifier(random_state=0)
arbre.fit(X_train, y_train)
predit = arbre.predict(X_test)
print("score :", accuracy_score(y_train, arbre.predict(X_train)))
erreurs = (predit == y_test).sum()
print(erreurs, "erreurs sur", len(y_test))
