# Mon chatbot v5 · LE CERVEAU · séance 6.2 · EXEMPLE DU CLUB 
import datetime
from ia_cenit import demande
from outils import OUTILS

NOM = "Le chatbot du club"
ROLE = ("Tu es le chatbot d'un club de football de jeunes. "
        "Tu réponds en français, en 3 phrases au plus.")
TEMPERATURE = 0          # séance 6.1 : 0 pour qu'il choisisse ses outils toujours de la même façon
REGLE_OUTILS = (" Pour compter des entraînements ou des séances, utilise toujours l'outil compter_entrainements ; "
                "ne devine jamais un nombre.")                                     # séance 6.1
# Séance 6.2 : au test, dès qu'il y avait un échange dans l'historique, l'IA n'appelait plus l'outil
# (0 sur 4) et inventait « 2 ». Pour ces questions-là, le programme envoie la question seule.
MOTS_OUTIL = ["combien d'entraînements", "combien d'entrainements", "combien de séances"]


def repondre(question, historique, fiche=None):
    """Renvoie DEUX choses : la réponse, et la liste des outils utilisés (séance 6.1)."""
    systeme = ROLE + " Nous sommes le " + datetime.date.today().strftime("%d/%m/%Y") + "." + REGLE_OUTILS
    if any(m in question.lower() for m in MOTS_OUTIL):                       # séance 6.2
        historique = []
    if fiche:
        systeme += " Fiche du club : « " + fiche["texte"] + " »"
    return demande(question, systeme=systeme, temperature=TEMPERATURE, historique=historique, outils=OUTILS)
