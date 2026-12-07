# Défi 2 : le détecteur d'avis
# 10 avis inventés, laissés après la soirée du club
mots_positifs = ["super", "génial", "top", "bravo",
                 "bien", "drôle", "adoré"]
mots_negatifs = ["nul", "long", "ennuyeux", "mal",
                 "pas", "bof", "raté"]

avis = [
    "Super soirée, le quiz était génial !",
    "Trop long et un peu ennuyeux.",
    "Top ambiance, bravo aux organisateurs",
    "Bof, les questions étaient nulles",
    "J'ai adoré le tir au but final",
    "Pas mal du tout !",
    "Génial, encore 2 h d'attente...",
    "Le son était raté, dommage",
    "Bien organisé et drôle",
    "Je reviendrai la semaine prochaine",
]

def score(texte):
    # TODO 1 : en minuscules, coupé en mots :
    #          texte.lower().split()
    #          et mot.strip(".,!?") pour la ponctuation
    # TODO 2 : +1 par mot positif, -1 par mot négatif
    # TODO 3 : rends le score
    ...

# TODO 4 : pour chaque avis, affiche son score et
#          "positif", "négatif" ou "neutre"
