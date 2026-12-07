# Chasse aux bugs · Un outil jamais appelé · séance 6.1
# La dev du club a écrit compter_entrainements(). Le testeur : « Le chatbot invente toujours le nombre ! »
# Il faut ia_cenit.py (version 6.1) dans le même dossier, et  ollama serve &
import datetime
from ia_cenit import demande

AUJOURD_HUI = datetime.date.today()
ROLE = ("Tu es l'assistant du club de foot. Tu réponds en français, en 2 phrases au plus. "
        "Nous sommes le " + AUJOURD_HUI.strftime("%d/%m/%Y") + ". "
        "Pour compter des entraînements, utilise toujours l'outil compter_entrainements ; ne devine jamais un nombre.")


def calculer(a: float, operation: str, b: float):
    """Fait un calcul exact entre deux nombres.
    a : le premier nombre
    operation : +, -, * ou /
    b : le deuxième nombre
    """
    return {"+": a + b, "-": a - b, "*": a * b, "/": a / b if b else "division par zéro"}.get(operation, "opération inconnue")


def compter_entrainements(date_fin: str):
    """Fonction du club."""
    fin = datetime.date.fromisoformat(date_fin)
    jour, n = AUJOURD_HUI, 0
    while True:
        jour += datetime.timedelta(days=1)
        if jour >= fin:
            print(n)
            return
        if jour.weekday() in (2, 5):              # mercredi et samedi
            n += 1


OUTILS = [calculer]

for question in ["Combien d'entraînements reste-t-il avant le tournoi du 14 décembre ?",
                 "Combien d'entraînements avant le 20 décembre ?"]:
    reponse, appels = demande(question, systeme=ROLE, temperature=0, outils=OUTILS)
    print("Toi :", question)
    print("IA  :", reponse)
    print("      Outil utilisé :", appels if appels else "aucun")
