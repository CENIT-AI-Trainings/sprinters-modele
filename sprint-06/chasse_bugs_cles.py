# Chasse aux bugs · séance 6.3 · le vérificateur de clés de la dev du club
#
# Avant la mise en ligne, la dev du club a écrit un vérificateur :
# il cherche le code secret dans tous les fichiers PUBLICS du dépôt.
# Elle le lance : « Aucune fuite, le dépôt est propre ! »
# Le testeur ouvre le dépôt public sur GitHub... et trouve la clé. 3 fois.
#
# Pas besoin de l'IA. Lance :  python chasse_bugs_cles.py

# Le code secret (dans ton Codespace, il est dans  os.environ["CENIT_IMAGES_CODE"] ).
# Ici, un code inventé pour l'exercice.
CLE = "cenit-7f3a9c21e5"

# Le dépôt du club, tel qu'il est envoyé sur GitHub : nom du fichier -> son texte.
DEPOT = {
    "app.py": 'import streamlit as st\nfrom cerveau import NOM, repondre\n\nst.title(NOM)\n',
    "ia_cenit.py": 'import os\nIMAGES_CODE = os.environ.get("CENIT_IMAGES_CODE", "cenit-7f3a9c21e5")\n',
    "README.md": "# Le chatbot du club\n\nPour tester les images : mon code est cenit-7f3a9c21e5\n",
    ".env": "CENIT_IMAGES_CODE=cenit-7f3a9c21e5\n",
    ".gitignore": "__pycache__/\n.evn\n",
}


def cherche_fuites(depot, cle):
    """Renvoie la liste des fuites : (fichier, numéro de ligne)."""
    fuites = []
    for nom in depot:
        if nom == ".env":
            continue                      # le .env n'est jamais envoyé sur GitHub
        if nom.endswith(".py"):
            for numero, ligne in enumerate(depot[nom].splitlines(), 1):
                if cle in ligne:
                    fuites.append((nom, numero))
        return fuites
    return fuites


fuites = cherche_fuites(DEPOT, CLE)
if fuites:
    for nom, numero in fuites:
        print("FUITE :", nom, "ligne", numero)
    print(len(fuites), "fuite(s) : change ton code secret, puis corrige.")
else:
    print("Aucune fuite, le dépôt est propre !")
