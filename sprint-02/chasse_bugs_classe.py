# La carte de joueur de la dev du club
# Attendu : « J1 · 1 buts »


class Joueur:
    def __int__(self, pseudo, poste):
        self.pseudo = pseudo
        self.poste = poste
        self.buts = 0

    def marquer(self):
        buts = self.buts + 1

    def carte(self):
        print(self.pseudo, "·", self.buts, "buts")


j1 = Joueur("J1", "attaquant")
j1.marquer
j1.carte()
