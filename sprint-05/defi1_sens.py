# Défi 1 · retrouver par le sens · séance 5.2
# Le testeur pose ses questions « comme un joueur ». Quelle fiche du club répond ?
# Lance-le dans le terminal :  python defi1_sens.py
import os
import re
from ia_cenit import sens, similarite

DOSSIER = "fiches_exemple"
QUESTIONS = [
    "Combien de temps on joue ?",
    "Est-ce que le goal a le droit de toucher la balle à la main ?",
    "Pourquoi j'ai des crampes ?",
    "C'est quand le training ?",
    "Qu'est-ce qui se passe si je prends deux avertissements ?",
]


def charger_fiches(dossier):
    """Lit chaque fichier .txt du dossier : {nom du fichier: texte}."""
    fiches = {}
    for nom in sorted(os.listdir(dossier)):
        if nom.endswith(".txt"):
            with open(os.path.join(dossier, nom), encoding="utf-8") as f:
                fiches[nom] = f.read().strip()
    return fiches


def mots(texte):
    """Les mots de plus de 2 lettres, en minuscules."""
    return set(m for m in re.findall(r"\w+", texte.lower()) if len(m) > 2)


def plus_proche_mots(question, fiches):
    """D'ABORD (déjà écrit) : la fiche qui a le plus de mots en commun avec la question."""
    meilleure, score_max = None, -1
    for nom, texte in fiches.items():
        score = len(mots(question) & mots(texte))
        if score > score_max:
            meilleure, score_max = nom, score
    return meilleure, score_max


def plus_proche_sens(question, vecteurs):
    """ENSUITE : la fiche dont le vecteur est le plus proche de celui de la question."""
    meilleure, score_max = None, -1
    # TODO 1 : le vecteur de la question
    #          v = sens(question)
    # TODO 2 : pour chaque fiche, score = similarite(v, vecteurs[nom])
    #          garde la fiche qui a le plus grand score (comme plus_proche_mots)
    return meilleure, round(score_max, 3)


fiches = charger_fiches(DOSSIER)
print(len(fiches), "fiches chargées")
vecteurs = {nom: sens(texte) for nom, texte in fiches.items()}   # une seule fois, au début

for question in QUESTIONS:
    print()
    print(question)
    print("  par les mots :", plus_proche_mots(question, fiches))
    print("  par le sens  :", plus_proche_sens(question, vecteurs))

# TODO 3 (POUR FINIR) : le sens se trompe encore sur des questions.
#          Réécris ces fiches avec les mots des joueurs (sans changer ce qu'elles disent),
#          puis relance. Combien de bonnes fiches sur 5 ?
