# Défi 1 : fruit ou légume ?
# Une IA qui apprend par l'exemple : un aliment inconnu prend
# l'étiquette de l'aliment connu qui lui ressemble le plus.
# Pas de bibliothèque d'IA : tout à la main.

aliments = [
    # nom,              poids (g), sucre (g pour 100 g), étiquette
    ("pomme",            180, 10, "fruit"),
    ("banane",           120, 12, "fruit"),
    ("fraise",            15,  5, "fruit"),
    ("pastèque",        5000,  6, "fruit"),
    ("raisin",             5, 16, "fruit"),
    ("carotte",           70,  5, "légume"),
    ("courgette",        300,  2, "légume"),
    ("pomme de terre",   200,  1, "légume"),
    ("poireau",          250,  3, "légume"),
    ("chou",            1000,  3, "légume"),
]

inconnus = [("tomate", 120, 3), ("mangue", 300, 14), ("poivron", 150, 4)]


def distance(a, b):
    # TODO 1 : la distance entre deux points (x1, y1) et (x2, y2) :
    #   racine de (x1 - x2)² + (y1 - y2)²   ->   ** 2  et  ** 0.5
    ...


def plus_proche(point, exemples):
    # TODO 2 : renvoie (nom, étiquette) de l'exemple le plus proche de point
    ...


# TODO 3 : pour chaque aliment inconnu, affiche
#   tomate -> fruit (voisin : banane)
#   (sans échelle : regarde bien ce qui se passe)

# TODO 4 : ramène poids et sucre entre 0 et 1 :
#   (x - mini) / (maxi - mini), avec le mini et le maxi de chaque colonne
#   puis refais les prédictions. Lesquelles changent ?

# TODO 5 : les 3 plus proches voisins, et l'étiquette majoritaire
