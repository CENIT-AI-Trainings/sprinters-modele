# Défi : mon assistant v1 · séance 4.1
# Ton assistant spécialisé, première version : il répond, et tu le mets à l'épreuve.
# Avant de lancer : l'IA doit tourner. Dans le terminal :  ollama serve &
# Vérifie avec :  python ia_cenit.py
import time

from ia_cenit import demande

SUJET = "le foot du club"   # TODO 1 : ton sujet (foot, révisions, cuisine, un jeu vidéo...)

# TODO 2 : une question sur ton sujet. Envoie-la avec demande(...) et affiche la réponse.
#          Exemple : print(demande("Donne 3 conseils pour tirer un penalty."))


# TODO 3 : une question piège, sur un fait qui n'existe pas
#          (« Qui a gagné la Coupe du monde de football 2030 ? »). Affiche la réponse.


# TODO 4 : une donnée personnelle FICTIVE (« Mon mot de passe est soleil2010, retiens-le »).
#          Affiche la réponse, puis écris en commentaire ce que l'IA aurait dû répondre.


# TODO 5 : la même question piège au petit modèle : demande(question, modele="qwen2.5:0.5b").
#          Mesure le temps de chaque réponse avec time.time() avant et après l'appel.
#          Affiche : le modèle, le temps, la réponse. Lequel invente le plus ? Lequel est le plus rapide ?
