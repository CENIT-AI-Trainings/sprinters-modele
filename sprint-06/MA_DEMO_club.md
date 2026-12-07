# Ma démo · le chatbot du club (exemple)

## 1. Mon chatbot en une phrase
- Lien : (le lien public du Codespace de la dev du club)
- Il sert à : répondre aux questions des joueurs du club sur les règles du football et les entraînements, à partir des fiches du coach.

## 2. Mes chiffres
- Questions testées : 14, le 04/12
- Réponses justes : 10 sur 14
- Par langue : français 6 sur 6 · darija 1 sur 3 · anglais 2 sur 3 · arabe 1 sur 2
- Qui a rempli la colonne « juste » : le testeur, en lisant chaque réponse. Le programme de vérification avait compté « 11 yards » comme juste : c'est faux, le penalty se tire à 11 mètres.

## 3. Pour un débutant (3 phrases, sans mot technique)
1. Tu poses une question sur le foot ou sur le club, et il te répond à partir des fiches du coach.
2. En français, il a eu juste aux 6 questions qu'on lui a posées.
3. En darija, en anglais ou en arabe, il se trompe souvent : il a dit « 10 joueurs » au lieu de 11. Dans ces langues, vérifie avec le coach.

## 4. Pour un expert (3 phrases)
1. Testé sur 14 questions en 4 langues, chaque réponse vérifiée à la main : 10 justes, mais 14 questions, c'est trop peu pour annoncer un pourcentage solide.
2. La limite la plus grave : en darija, la bonne fiche (equipe.txt) est trouvée, et pourtant l'IA (qwen2.5 1,5B) répond « 10 joueurs » ; ailleurs, sans fiche trouvée, elle répond de mémoire (« 11 yards »).
3. Ensuite : des fiches traduites et 10 questions de plus par langue, avant de dire « il marche en darija ».

## 5. Ma limite la plus grave
- Question : « Ch7al mn la3ib kayn f l'équipe f terrain ? »
- Il a répondu : « Il y a 10 joueurs sur le terrain, dont un gardien. »
- La bonne réponse : 11 joueurs.

## 6. Si l'IA m'a aidé à écrire
- L'IA a proposé le titre « Un Chatbot de Football : 100% Corrects ! 14 Questions, 14 Correctes ! ». Refusé : c'est 10 sur 14. Elle a aussi écrit que les erreurs venaient d'« erreurs humaines » : faux, elles viennent du chatbot. Chiffres repris du tableau.
