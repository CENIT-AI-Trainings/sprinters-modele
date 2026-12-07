# Chasse aux bugs · séance 5.2 · le chatbot répond à côté
# La dev du club a branché les fiches du club sur son chatbot.
# Le testeur dit : « Il répond à côté ! » 3 bugs, découverts l'un après l'autre.
# À lancer à côté du dossier fiches_exemple/ :  python chasse_bugs_documents.py
import os
from ia_cenit import demande, sens, similarite

DOSSIER = "fiches_exemple"
ROLE = "Tu es le chatbot du club de foot. Tu réponds en 2 phrases au plus."

fiches = []
for nom in sorted(os.listdir(DOSSIER)):
    if nom.endswith(".txt"):
        with open(nom, encoding="utf-8") as f:
            texte = f.read().strip()
        fiches.append({"nom": nom, "texte": texte, "vecteur": sens(texte)})

for question in ["Le goal peut-il prendre la balle à la main ?", "C'est quand le training ?"]:
    v = sens(question)
    scores = []
    for fiche in fiches:
        scores.append((similarite(v, fiche["vecteur"]), fiche["nom"], fiche["texte"]))
    score, nom, texte = sorted(scores)[0]
    reponse = demande(question, systeme=ROLE, temperature=0.3)
    print(question)
    print("  ->", reponse)
    print("  Source :", nom, round(score, 2))
