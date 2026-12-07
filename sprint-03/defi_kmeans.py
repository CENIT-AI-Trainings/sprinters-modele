# Défi : k-means à la main · séance 3.4
# 30 dessins, SANS leurs étiquettes : k-means cherche 3 groupes tout seul.
# Puis, seulement à la fin, on regarde si ses groupes sont nos familles.
import csv
import random

lignes = list(csv.reader(open("dessins_mini.csv", encoding="utf-8")))[1:]
etiquettes = [l[0] for l in lignes]   # cachées à k-means : on ne s'en sert qu'à la fin, pour comparer
dessins = [[int(v) for v in l[1:]] for l in lignes]


def distance(a, b):
    """Comme en 3.1 : la somme des carrés des différences (ici, le nombre de cases différentes)."""
    return sum((x - y) ** 2 for x, y in zip(a, b))


def dessine(d):
    for ligne in range(5):
        print("".join("#" if d[ligne * 5 + c] >= 0.5 else "." for c in range(5)))


K = 3
random.seed(7)                                   # le même tirage pour tout le monde
depart = random.sample(range(len(dessins)), K)   # 3 dessins pris au hasard comme centres
centres = [dessins[i][:] for i in depart]
print("Dessins de départ :", depart)


# ---------- Étape 1 ----------
# TODO 1 : groupe_de(dessin, centres) renvoie le numéro (0, 1 ou 2) du centre le plus proche.
#          Indice : la liste des 3 distances, puis .index(min(...)).
def groupe_de(dessin, centres):
    pass


# TODO 2 : groupes = le groupe de chaque dessin, puis afficher la taille de chaque groupe.
#          Sortie attendue : Après le 1er rangement : [8, 7, 15]


# ---------- Étape 2 ----------
# TODO 3 : moyenne(liste) renvoie le dessin moyen : 25 nombres entre 0 et 1.
#          Indice : zip(*liste) donne les colonnes.

# TODO 4 : kmeans(centres) : ranger, recalculer chaque centre (la moyenne de son groupe),
#          recommencer jusqu'à ce que plus aucun dessin ne change de groupe.
#          Un groupe vide garde son ancien centre. Renvoie groupes, centres et le nombre de tours.
#          Sortie attendue : Stable après 3 tours : [7, 7, 16]

# TODO 5 : MAINTENANT seulement, les étiquettes : le tableau groupes × familles (rond, croix, trait),
#          et combien de dessins sont dans le groupe de leur famille (le plus grand nombre de chaque ligne).
#          Sortie attendue : Dans le groupe de leur famille : 24 / 30


# ---------- Étape 3 ----------
# TODO 6 : inertie = la somme des distances de chaque dessin à son centre (plus c'est petit, plus les groupes sont serrés).
#          10 départs (random.seed(0) à random.seed(9)) : garde celui de plus petite inertie.
#          Combien de dessins sont alors dans le groupe de leur famille ?
# TODO 7 : vérifie avec scikit-learn : KMeans(n_clusters=3, n_init=10, random_state=0).fit(dessins), puis .inertia_
# TODO 8 : l'inertie de nos 3 vraies familles (centre = moyenne de chaque famille). Plus grande ou plus petite ?
#          En une phrase : sur quoi k-means regroupe-t-il les dessins ?
