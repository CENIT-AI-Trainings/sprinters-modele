# Défi 3 : mon IA de dessins · v1 (les plus proches voisins, à la main)
# Chaque dessin est une grille 5 x 5 : 25 cases, 1 = noir, 0 = blanc.
# Les nombres sont déjà entre 0 et 1 : pas besoin de remettre à l'échelle.
import csv

FICHIER = "dessins_mini.csv"


def charger():
    exemples = []
    with open(FICHIER, newline="", encoding="utf-8") as f:
        for ligne in csv.DictReader(f):
            pixels = [int(ligne["p%d" % i]) for i in range(25)]
            exemples.append((pixels, ligne["etiquette"]))
    return exemples


def vers_pixels(grille):
    # ["..#..", ...] -> 25 nombres
    return [1 if c == "#" else 0 for ligne in grille for c in ligne]


def distance(a, b):
    # TODO 1 : la distance entre deux dessins de 25 nombres
    #   racine de la somme des (a[i] - b[i])²
    ...


def devine(pixels, exemples):
    # TODO 2 : l'étiquette du dessin le plus proche
    ...


tests = [
    [".....", ".###.", ".#.#.", ".###.", "....."],     # un petit rond
    ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"],     # une croix
    [".....", ".....", ".....", "#####", "....."],     # un trait couché
]

exemples = charger()
print(len(exemples), "dessins appris")
# TODO 3 : pour chaque test, affiche ce que l'IA devine
# TODO 4 : demande un dessin au clavier (5 lignes de . et #)
# TODO 5 : les 3 plus proches voisins, un vote,
#   et « J'hésite » si les 3 ne sont pas d'accord
