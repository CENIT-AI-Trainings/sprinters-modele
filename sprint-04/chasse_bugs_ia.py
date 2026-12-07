# Chasse aux bugs · séance 4.1 · l'appel qui échoue
# La dev du club a écrit sa propre fonction pour parler à l'IA, sans ia_cenit.py.
# Son programme ne marche pas. Trouve les 3 bugs.
import json
import urllib.request

ADRESSE = "http://127.0.0.1:11343"


def demande(question):
    corps = json.dumps({
        "model": "qwen2.5:15b",
        "messages": [{"role": "user", "content": question}],
        "stream": False,
    }).encode("utf-8")
    requete = urllib.request.Request(ADRESSE + "/api/chat", corps, {"Content-Type": "application/json"})
    reponse = json.load(urllib.request.urlopen(requete, timeout=300))
    return reponse["reponse"]


print(demande("Dis bonjour au club en une phrase."))
