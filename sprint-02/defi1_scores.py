# Défi 1 : le carnet de scores
# Tes scores sont gardés dans scores.csv, même après la fermeture.
import csv
import os

FICHIER = "scores.csv"
scores = []

# TODO 1 : si scores.csv existe (os.path.exists), lis-le avec
#          with open(FICHIER, newline="") et csv.reader,
#          et range chaque score dans la liste scores

# TODO 2 : demande un nouveau score avec input() et ajoute-le

# TODO 3 : réécris tout le carnet avec
#          with open(FICHIER, "w", newline="") et csv.writer

# TODO 4 : affiche le nombre de scores et le total
#          attention : un nombre lu dans un CSV est du texte !
