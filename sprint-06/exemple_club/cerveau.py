# dans cerveau.py : 3 changements
import datetime                                                       # 1 · en haut
from outils import OUTILS

TEMPERATURE = 0                                                       # 2 · il choisit ses outils toujours pareil
REGLE_OUTILS = (" Pour compter des entraînements ou des séances, utilise toujours l'outil "
                "compter_entrainements ; ne devine jamais un nombre.")   # adapte à TON outil


def repondre(question, historique, fiche=None):                       # 3 · remplace repondre()
    """Renvoie DEUX choses : la réponse, et la liste des outils utilisés."""
    systeme = ROLE + " Nous sommes le " + datetime.date.today().strftime("%d/%m/%Y") + "." + REGLE_OUTILS
    if fiche:
        systeme += " Fiche : « " + fiche["texte"] + " »"
    return demande(question, systeme=systeme, temperature=TEMPERATURE, historique=historique, outils=OUTILS)
