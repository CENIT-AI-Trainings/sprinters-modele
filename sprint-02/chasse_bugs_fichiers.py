# Le carnet de la dev du club : ajoute un score, puis affiche le total
score = input("Score du match ? ")
with open("carnet.csv", "w") as f:
    f.write(score + "\n")

total = 0
with open("carnet.cvs") as f:
    for ligne in f:
        total = total + ligne.strip()
print("Total :", total)
