# graphique_resultats.py · séance 6.4 · le graphique de ta démo
# Lit resultats.csv (une ligne par question : langue, question, fiche, reponse, juste)
# et dessine, pour chaque langue, combien de réponses sont justes.
# La colonne « juste » (oui / non), c'est TOI qui la remplis, après avoir lu la réponse.
import csv

import matplotlib
matplotlib.use("Agg")                      # dessine dans un fichier, sans fenêtre
import matplotlib.pyplot as plt

FICHIER = "resultats.csv"           # ton fichier de tests

totaux = {}                                 # langue -> [justes, questions]
with open(FICHIER, encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        langue = ligne["langue"]
        if langue not in totaux:
            totaux[langue] = [0, 0]
        totaux[langue][1] += 1
        if ligne["juste"].strip().lower() == "oui":
            totaux[langue][0] += 1

langues = list(totaux)
taux = [100 * totaux[l][0] / totaux[l][1] for l in langues]

plt.figure(figsize=(7, 4))
barres = plt.bar(langues, taux, color="#14213D")
for barre, l in zip(barres, langues):
    justes, total = totaux[l]
    plt.text(barre.get_x() + barre.get_width() / 2, barre.get_height() + 2,
             str(justes) + " sur " + str(total), ha="center")
plt.ylim(0, 115)
plt.ylabel("Réponses justes (%)")
plt.title("Mon chatbot : réponses justes selon la langue")
plt.tight_layout()
plt.savefig("resultats.png", dpi=120)

total_justes = sum(t[0] for t in totaux.values())
total = sum(t[1] for t in totaux.values())
print(total_justes, "réponses justes sur", total)
for l in langues:
    print(" ", l, ":", totaux[l][0], "sur", totaux[l][1])
print("Graphique : resultats.png")
