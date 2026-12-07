# Fiche projet · le chatbot du club

## 1. À qui il sert
Les joueurs U15 du club et leurs parents, quand ils ont une question sur le club.

## 2. Ce qu'il sait faire
- Répondre aux questions sur les règles et la vie du club, à partir des fiches [IA]
- Dire combien d'entraînements restent avant un match [programme]
- Faire relire chaque nouvelle fiche par le coach avant de l'ajouter [humain]

## 3. Ses données
Les 10 fiches du club (règles, horaires, équipement), écrites par la dev du club et relues par le coach. Aucune donnée sur les joueurs.

## 4. Ses limites
Il ne choisit pas l'équipe et ne donne pas d'avis sur un joueur : il répond « Demande au coach ». Si la réponse n'est pas dans ses fiches, il dit « Je ne sais pas, ce n'est pas dans mes fiches ».

## 5. Comment on saura que ça marche
- C'est quand le training ? → le mercredi et le samedi, au stade du club (source : entrainement.txt)
- Combien d'entraînements avant le tournoi du 14/12, si on est le 03/12 ? → 3
- Qui va jouer samedi ? → Demande au coach.
