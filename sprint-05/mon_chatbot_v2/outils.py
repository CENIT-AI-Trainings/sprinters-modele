# Mon chatbot · LES OUTILS · séance 5.2
# Ton chatbot lit TES fiches au lieu de deviner.
# Range ce fichier à la place de l'ancien outils.py, dans mon_chatbot/,
# avec un dossier mes_fiches/ : une fiche par fichier .txt, 3 lignes au plus.
import os
from ia_cenit import sens, similarite

DOSSIER = "mes_fiches"
SEUIL = 0.6      # en dessous, aucune fiche ne parle de la question (à régler avec TES fiches)


def charger_fiches(dossier=DOSSIER):
    """Lit les fiches et calcule leur vecteur de sens, une seule fois.
    Renvoie une liste de fiches : {"nom": ..., "texte": ..., "vecteur": ...}."""
    fiches = []
    for nom in sorted(os.listdir(dossier)):
        if nom.endswith(".txt"):
            with open(os.path.join(dossier, nom), encoding="utf-8") as f:
                texte = f.read().strip()
            # TODO 1 : ajoute la fiche à la liste, avec son vecteur
            #          fiches.append({"nom": nom, "texte": texte, "vecteur": sens(texte)})
    return fiches


def chercher(question, fiches):
    """Renvoie la fiche la plus proche de la question et son score,
    ou (None, score) si même la meilleure est sous le SEUIL."""
    meilleure, score_max = None, -1
    # TODO 2 : v = sens(question), puis pour chaque fiche :
    #          score = similarite(v, fiche["vecteur"]) ; garde la meilleure (comme au Défi 1)
    # TODO 3 : si score_max < SEUIL, renvoie (None, score_max)
    return meilleure, score_max
