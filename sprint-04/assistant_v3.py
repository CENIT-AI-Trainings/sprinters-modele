# Mon assistant v3 · séance 4.3 : il voit des images, et tu sais ce qu'il coûte
from ia_cenit import demande, voir

ROLE = "Tu es ..."   # reprends le rôle de ton assistant v2
TEMPERATURE = 0.3
historique = []

# Tarif d'EXEMPLE (fictif) : 1 € le million de tokens. Les vrais prix changent selon les fournisseurs.
PRIX_PAR_TOKEN = 1 / 1_000_000
IMAGES_MAX = 3           # vigilance : on limite le nombre d'images
tokens_total = 0
images = 0

print("Mon assistant v3. Écris image <fichier> pour lui montrer une image, quitter pour arrêter.")

# TODO 1 : reprends la boucle de ton assistant v2, mais appelle
#          demande(..., details=True) : elle renvoie (texte, infos).
#          Ajoute infos["tokens_entree"] + infos["tokens_sortie"] à tokens_total.

# TODO 2 : si la question commence par "image " :
#          - refuse si images == IMAGES_MAX
#          - sinon : texte, infos = voir(chemin, details=True), puis traduis-le avec demande()
#          - compte ses tokens, et images += 1
#          - range dans historique : {"role": "user", "content": "Décris l'image " + chemin}
#            puis la traduction comme réponse de l'assistant

# TODO 3 : après chaque échange, affiche le coût estimé de la conversation :
#          tokens_total et tokens_total * PRIX_PAR_TOKEN, en euros (4 chiffres après la virgule)
