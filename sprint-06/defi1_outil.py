# Défi 1 · La calculette de l'IA · séance 6.1
# Il faut ia_cenit.py (version 6.1) dans le même dossier, et  ollama serve &  dans le terminal.
from ia_cenit import demande

QUESTION = "Combien font 1234 × 56 ?"


def calculer(a: float, operation: str, b: float):
    """Fait un calcul exact entre deux nombres. À utiliser pour toute opération.
    a : le premier nombre
    operation : +, -, * ou /
    b : le deuxième nombre
    """
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation in ("*", "x", "×"):
        return a * b
    if operation == "/":
        return a / b if b != 0 else "division par zéro"
    return "opération inconnue"


# ÉTAPE 1 · l'IA seule, 3 fois
for essai in range(3):
    print("Sans outil :", demande(QUESTION))

# ÉTAPE 2 · l'IA avec la calculette
# TODO 1 : donne la calculette à l'IA :  outils=[calculer]
reponse, appels = demande(QUESTION, outils=[])
print("Avec outil :", reponse)
# TODO 2 : affiche les outils utilisés, ou « aucun » si la liste est vide :
#          print("Outil utilisé :", appels if appels else "aucun")

# ÉTAPE 3 · lire l'appel
# TODO 3 : pose ces 2 questions avec la calculette, et affiche chaque fois l'outil utilisé :
#          "Si on partage 250 dirhams entre 7 joueurs, ça fait combien chacun ?"
#          "Combien font 15 % de 80 ?"
#          Calcule les bonnes valeurs à la main. L'IA a-t-elle choisi la bonne opération ?
#          Ta réponse finale reprend-elle bien le résultat de l'outil ?

# (Lycée) Pour voir ce que l'IA reçoit vraiment :
#          from ia_cenit import fiche_outil
#          print(fiche_outil(calculer))
