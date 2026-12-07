from ia_cenit import demande
ROLE = ("Tu es l'assistant d'un club de football "
        "de jeunes, à Rabat.")

while True:
    historique = []
    question = input("Toi : ")
    if question == "quitter":
        break
    reponse = demande(question, systeme=ROLE,
                      historique=historique)
    print("IA :", reponse)
    nouveau = {"role": "user", "content": question}
    historique = historique.append(nouveau)
