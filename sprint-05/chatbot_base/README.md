# chatbot_base · la base CENIT du Sprint 5

Un chatbot, trois parties, un fichier par partie :

- `app.py` : l'écran (la page Streamlit)
- `cerveau.py` : le cerveau (le rôle, la température, `repondre()`)
- `outils.py` : les outils (vide : on le remplit en 5.2)

Il a besoin de `ia_cenit.py` (version 4.3) dans le même dossier.

Pour le lancer :

    ollama serve &
    streamlit run app.py

Puis « Ouvrir dans le navigateur » sur le port 8501.
