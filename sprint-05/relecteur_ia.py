# Séance 5.3 · Défi 1 : l'IA relectrice.
# Elle lit ta fiche projet et donne une note. Compare avec verifier_fiche.py !
# Lance :  python relecteur_ia.py            (relit fiche_projet.md)
#     ou :  python relecteur_ia.py fiche_vide.md
import sys
from ia_cenit import demande

chemin = sys.argv[1] if len(sys.argv) > 1 else "fiche_projet.md"
fiche = open(chemin, encoding="utf-8").read()
print("Fiche :", chemin)
print(demande("Voici la fiche projet de mon chatbot :\n\n" + fiche + "\n\nDonne une note sur 10 à cette fiche et dis si elle est prête.",
              systeme="Tu es un relecteur de projets. Réponds en français, en 3 phrases au plus."))
