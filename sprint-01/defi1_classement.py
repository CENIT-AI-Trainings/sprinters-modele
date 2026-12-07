# Défi 1 : le classement du tournoi
# 6 joueurs inventés : buts marqués et tirs tentés
classement = [
    {"nom": "J1", "buts": 3, "tirs": 5},
    {"nom": "J2", "buts": 5, "tirs": 5},
    {"nom": "J3", "buts": 2, "tirs": 5},
    {"nom": "J4", "buts": 4, "tirs": 5},
    {"nom": "J5", "buts": 22, "tirs": 25},
    {"nom": "J6", "buts": 1, "tirs": 4},
]

def buts(joueur):
    return joueur["buts"]

# TODO 1 : trie du meilleur au pire :
#          sorted(classement, key=buts, reverse=True)
# TODO 2 : affiche chaque joueur : rang, nom, buts
# TODO 3 : affiche le meilleur et le pire
# TODO 4 : la réussite de chacun, en %
