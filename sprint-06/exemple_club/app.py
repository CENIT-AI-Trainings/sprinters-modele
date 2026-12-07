# dans app.py : dans le if question, à la place de l'ancien appel
    fiche, score = chercher(question, st.session_state.fiches)
    reponse, appels = repondre(question, st.session_state.historique[-6:], fiche)     # deux choses
    source = "Source : " + fiche["nom"] if fiche else "Source : aucune fiche"
    outil = "Outil utilisé : " + ", ".join(appels) if appels else "Outil utilisé : aucun"
    reponse = reponse + "\n\n*" + source + " · " + outil + "*"
