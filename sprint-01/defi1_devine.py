# Défi 1 : devine le nombre
import random

secret = random.randint(1, 100)
essais = 0
trouve = False
print("J'ai choisi un nombre entre 1 et 100.")

# TODO 1 : tant que trouve vaut False, répète :
# TODO 2 :   demande un nombre avec int(input())
# TODO 3 :   ajoute 1 à essais
# TODO 4 :   "Trop petit !", "Trop grand !" ou "Trouvé !"
#            et, si c'est trouvé, trouve = True
