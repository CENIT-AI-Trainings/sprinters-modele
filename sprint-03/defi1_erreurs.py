# Défi 1 : le tableau des erreurs du filtre anti-spam du club

# (message, vraie étiquette, réponse du filtre)
messages = [
    ("Tu as gagné 1 000 DH, clique ici !!!",             "spam",   "spam"),
    ("Match samedi à 15 h, qui vient ?",                  "normal", "normal"),
    ("Skins gratuits pour ton jeu : lien-cadeau.xyz",     "spam",   "spam"),
    ("J3 a oublié son maillot au stade",                  "normal", "normal"),
    ("Tu as gagné le tournoi, bravo !!!",                 "normal", "spam"),
    ("Ton compte va être supprimé, envoie ton mot de passe", "spam", "spam"),
    ("Qui a le code de l'exercice 2 ?",                   "normal", "normal"),
    ("Rejoins mon serveur, cadeaux pour tous",            "spam",   "normal"),
    ("Entraînement annulé à cause de la pluie",           "normal", "normal"),
    ("Byte42 a partagé son graphique",                    "normal", "normal"),
    ("Promo -90 % sur les maillots, offre limitée",       "spam",   "normal"),
    ("Le quiz de la semaine est en ligne",                "normal", "normal"),
    ("J5, tu peux m'envoyer le lien du dépôt ?",          "normal", "normal"),
    ("Bien joué pour la démo hier",                       "normal", "normal"),
    ("On se retrouve à 18 h en visio",                    "normal", "normal"),
    ("La météo annonce du vent pour samedi",              "normal", "normal"),
    ("J1 et J2 sont en équipe bleue",                     "normal", "normal"),
    ("Merci pour l'aide sur le bug !",                    "normal", "normal"),
    ("Nouvelle séance publiée sur la plateforme",         "normal", "normal"),
    ("Qui veut tester mon IA de dessins ?",               "normal", "normal"),
]
# Positif = spam : c'est ce que le filtre cherche.

# TODO 1 : compte VP, FP, FN et VN avec une boucle
#   VP : spam, et le filtre dit spam        FN : spam, mais le filtre dit normal
#   FP : normal, mais le filtre dit spam    VN : normal, et le filtre dit normal
# TODO 2 : affiche le tableau des erreurs (2 lignes, 2 colonnes)
# TODO 3 : précision = VP / (VP + FP), rappel = VP / (VP + FN),
#   justesse = bonnes réponses / nombre de messages
# TODO 4 : le filtre « paresseux » répond toujours « normal » :
#   calcule sa justesse et son rappel. Que remarques-tu ?
# TODO 5 : vérifie avec scikit-learn :
#   from sklearn.metrics import confusion_matrix, precision_score, recall_score
