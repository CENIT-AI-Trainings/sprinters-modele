# Mon assistant v2 · séance 4.2 : un rôle, une température, une mémoire
from ia_cenit import demande

ROLE = "Tu es ..."   # TODO 1 : le rôle de ton assistant (ton sujet de la 4.1),
                     #          son ton, ce qu'il fait et ce qu'il refuse
TEMPERATURE = 0.7    # TODO 2 : 0 = sage, 1 = créative. Choisis, et dis pourquoi.
historique = []      # la mémoire : tous les messages déjà échangés

print("Mon assistant v2. Écris quitter pour arrêter.")

# TODO 3 : une boucle while qui
#   - lit la question :  question = input("Toi : ")
#   - s'arrête si la question est "quitter"
#   - appelle demande(question, systeme=ROLE, temperature=TEMPERATURE,
#                     historique=historique) et affiche la réponse
#   - ajoute la question ET la réponse à historique :
#       {"role": "user", "content": question}
#       {"role": "assistant", "content": reponse}

# TODO 4 : à la fin de chaque tour, ne garde que les 6 derniers messages
#          (historique = historique[-6:]) et affiche combien de caractères
#          partiront au prochain appel : chaque appel coûte.
