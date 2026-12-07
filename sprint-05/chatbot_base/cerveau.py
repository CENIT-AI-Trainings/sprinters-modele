# Mon chatbot v1 · LE CERVEAU : son rôle, sa température, sa façon de répondre
from ia_cenit import demande

NOM = "Mon chatbot"          # TODO 1 : le nom de ton chatbot
ROLE = ("Tu es le chatbot de ... "                 # TODO 1 : ton thème
        "Tu réponds en français, en 3 phrases au plus. "
        "Si tu ne sais pas, dis-le.")
TEMPERATURE = 0.3


def repondre(question, historique):
    """Envoie la question, avec le rôle et les messages d'avant, et renvoie la réponse."""
    return demande(question, systeme=ROLE, temperature=TEMPERATURE, historique=historique)
