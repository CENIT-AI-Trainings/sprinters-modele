# Chasse aux bugs : la distance de la dev du club
# Elle veut savoir si la tomate (120 g, 3 g de sucre) ressemble
# plutôt à un fruit ou à un légume. Attendu : légume (voisin : poireau).
aliments = [("pomme", 180, 10, "fruit"), ("banane", 120, 12, "fruit"),
            ("fraise", 15, 5, "fruit"), ("pastèque", 5000, 6, "fruit"),
            ("carotte", 70, 5, "légume"), ("poireau", 250, 3, "légume"),
            ("chou", 1000, 3, "légume")]

poids = [a[1] for a in aliments]
sucres = [a[2] for a in aliments]

def echelle(p, s):
    return ((p - min(poids)) / (max(poids) - min(poids)),
            (s - min(poids)) / (max(poids) - min(poids)))

def distance(a, b):
    d = 0
    for i in range(2):
        d = d + (a[i] - b[i])
    return d ** 0.5

tomate = echelle(120, 3)
meilleur = None
for nom, p, s, etiquette in aliments:
    d = distance(tomate, echelle(p, s))
    if meilleur is None or d > meilleur[0]:
        meilleur = (d, nom, etiquette)
print("tomate ->", meilleur[2], "(voisin :", meilleur[1] + ")")
