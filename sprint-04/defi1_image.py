# Défi 1 : décris cette image · séance 4.3
# Une IA qui voit (moondream), une IA qui traduit (l'IA du club), et une image à créer.
from ia_cenit import demande, voir, cree_dessin, cree_image

IMAGE = "images/gardien.jpg"     # ou images/dev_du_club.jpg, images/panier.jpg

# 1. Décrire : l'IA qui voit répond en anglais
description = voir(IMAGE)
print("--- Ce qu'elle voit (anglais)")
print(description)

# TODO 1 : TRADUIRE la description en français avec demande() (température 0)
traduction = "..."
print("\n--- En français")
print(traduction)

# TODO 2 : POSER UNE QUESTION précise sur l'image avec voir(IMAGE, "...")
#          en anglais : combien de personnes ? quel sport ? que tient chacun ?
# Puis écris en commentaire ce qui est faux dans sa réponse.

# TODO 3 : CRÉER une image de la mascotte du club.
#          D'abord avec la passerelle CENIT : cree_image("...")
#          Si elle refuse ou n'existe pas (RuntimeError) : cree_dessin("...")
#          Ouvre le fichier créé, puis écris en commentaire ce que tu en penses.
