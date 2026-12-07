# ia_cenit.py · fourni par CENIT · Sprint 5 (version 5.2)
# Parle à l'IA du club. Tu n'as pas besoin de modifier ce fichier :
# dans ton code, écris simplement  from ia_cenit import demande, sens, similarite
# (et toujours voir, cree_dessin, cree_image de la séance 4.3)
#
# Rien de secret dans le code : les adresses et ton code personnel sont lus
# dans l'environnement (les secrets de ton Codespace), jamais écrits ici.
import base64
import json
import math
import os
import re
import time
import urllib.error
import urllib.request

ADRESSE = os.environ.get("CENIT_IA_ADRESSE", "http://127.0.0.1:11434")
MODELE = os.environ.get("CENIT_IA_MODELE", "qwen2.5:1.5b")
MODELE_VISION = os.environ.get("CENIT_IA_VISION", "moondream")
MODELE_SENS = os.environ.get("CENIT_IA_SENS", "nomic-embed-text")   # les vecteurs de sens (séance 5.2)
IMAGES_ADRESSE = os.environ.get("CENIT_IMAGES_ADRESSE")   # la passerelle d'images CENIT (séance 4.3)
IMAGES_CODE = os.environ.get("CENIT_IMAGES_CODE")         # ton code personnel : un secret du Codespace


def _envoie(url, corps, entetes=None, delai=300):
    donnees = json.dumps(corps).encode("utf-8")
    requete = urllib.request.Request(url, donnees, {"Content-Type": "application/json", **(entetes or {})})
    return json.load(urllib.request.urlopen(requete, timeout=delai))


def _ollama(chemin, corps):
    try:
        return _envoie(ADRESSE + chemin, corps)
    except urllib.error.HTTPError:
        raise
    except urllib.error.URLError as erreur:
        raise RuntimeError("L'IA ne répond pas. As-tu lancé  ollama serve &  dans le terminal ? (" + str(erreur) + ")")


def demande(question, modele=MODELE, systeme=None, temperature=0.7, historique=None, details=False):
    """Envoie une question à l'IA et renvoie sa réponse (du texte).

    systeme     : le rôle de l'assistant (séance 4.2)
    temperature : 0 = sage, 1 = créative (séance 4.2)
    historique  : la liste des messages déjà échangés (séance 4.2)
    details     : True pour recevoir aussi le temps et les tokens (séance 4.3)
    """
    messages = []
    if systeme:
        messages.append({"role": "system", "content": systeme})
    messages += historique or []
    messages.append({"role": "user", "content": question})
    debut = time.time()
    reponse = _ollama("/api/chat", {"model": modele, "messages": messages, "stream": False,
                                    "options": {"temperature": temperature}})
    texte = reponse["message"]["content"].strip()
    if details:
        return texte, {"secondes": round(time.time() - debut, 1), "tokens": reponse.get("eval_count", 0),
                       "tokens_entree": reponse.get("prompt_eval_count", 0), "tokens_sortie": reponse.get("eval_count", 0)}
    return texte


def voir(chemin_image, question="Describe this image.", details=False):
    """Fait décrire une image par l'IA qui voit (moondream). Elle répond en anglais.

    details : True pour recevoir aussi le temps et les tokens (une image en coûte beaucoup).
    """
    with open(chemin_image, "rb") as fichier:
        image = base64.b64encode(fichier.read()).decode("ascii")
    debut = time.time()
    reponse = _ollama("/api/generate", {"model": MODELE_VISION, "prompt": question, "images": [image], "stream": False})
    texte = reponse["response"].strip()
    if details:
        return texte, {"secondes": round(time.time() - debut, 1), "tokens_entree": reponse.get("prompt_eval_count", 0),
                       "tokens_sortie": reponse.get("eval_count", 0)}
    return texte


def cree_dessin(description, fichier="dessin.svg"):
    """Demande à l'IA de texte le code SVG d'un dessin, et l'enregistre. Gratuit, local... et très simple."""
    question = ("Écris le code SVG (viewBox 0 0 200 200) de : " + description +
                ". Réponds uniquement par le code SVG.")
    reponse = _ollama("/api/chat", {"model": MODELE, "messages": [{"role": "user", "content": question}], "stream": False,
                                    "options": {"temperature": 0.3, "num_predict": 700}})
    texte = reponse["message"]["content"]
    trouve = re.search(r"<svg.*?</svg>", texte, re.S)
    code = trouve.group(0) if trouve else texte.replace("```svg", "").replace("```", "").strip()
    with open(fichier, "w", encoding="utf-8") as f:
        f.write(code)
    return fichier


def cree_image(description, fichier="image.png"):
    """Crée une vraie image avec la passerelle d'images CENIT (payante pour CENIT : quelques images par jour).

    Renvoie un dictionnaire : le fichier créé, le coût de l'image en dollars, les images qui te restent aujourd'hui.
    """
    if not IMAGES_ADRESSE or not IMAGES_CODE:
        raise RuntimeError("Pas de passerelle d'images : il manque CENIT_IMAGES_ADRESSE ou ton code CENIT_IMAGES_CODE "
                           "dans les secrets de ton Codespace. En attendant, utilise cree_dessin().")
    try:
        reponse = _envoie(IMAGES_ADRESSE, {"description": description},
                          {"Authorization": "Bearer " + IMAGES_CODE}, delai=120)
    except urllib.error.HTTPError as erreur:
        try:
            message = json.load(erreur).get("erreur", "")
        except Exception:
            message = ""
        raise RuntimeError("La passerelle a refusé (" + str(erreur.code) + ") : " + message)
    except urllib.error.URLError as erreur:
        raise RuntimeError("La passerelle d'images ne répond pas (" + str(erreur) + ")")
    with open(fichier, "wb") as f:
        f.write(base64.b64decode(reponse["image"]))
    return {"fichier": fichier, "cout": reponse.get("cout"), "restantes": reponse.get("restantes")}


def sens(texte):
    """Renvoie le vecteur de sens d'un texte : une liste de 768 nombres (séance 5.2).

    Deux textes de sens proche ont des vecteurs proches, même sans mot en commun.
    """
    try:
        reponse = _ollama("/api/embed", {"model": MODELE_SENS, "input": texte})
    except urllib.error.HTTPError as erreur:
        if erreur.code == 404:
            raise RuntimeError("Le modèle de sens manque. Tape dans le terminal :  ollama pull " + MODELE_SENS)
        raise
    return reponse["embeddings"][0]


def similarite(a, b):
    """Dit si deux vecteurs de sens sont proches : 1 = même sens, vers 0 = rien à voir (séance 5.2)."""
    produit = sum(x * y for x, y in zip(a, b))
    return produit / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


if __name__ == "__main__":
    print(demande("Dis bonjour au club en une phrase."))
