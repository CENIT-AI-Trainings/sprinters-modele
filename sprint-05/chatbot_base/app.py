# Mon chatbot v1 · séance 5.1 · L'ÉCRAN
# Lance-le dans le terminal :  streamlit run app.py
import streamlit as st
from cerveau import NOM, repondre

st.title(NOM)
st.caption("Mon chatbot · Sprint 5 · base CENIT")

# Rappel : à chaque message, Streamlit relit TOUT ce fichier, de haut en bas.

# TODO 2 : la mémoire de la page, créée une seule fois :
#          if "historique" not in st.session_state:
#              st.session_state.historique = []

# TODO 3 : affiche chaque message déjà échangé dans une bulle :
#          for message in st.session_state.historique:
#              with st.chat_message(message["role"]):
#                  st.write(message["content"])

question = st.chat_input("Écris ta question")
if question:
    with st.chat_message("user"):
        st.write(question)
    reponse = repondre(question, [])   # TODO 4 : envoie les 6 derniers messages : st.session_state.historique[-6:]
    with st.chat_message("assistant"):
        st.write(reponse)
    # TODO 2 (suite) : range la question ("user") et la réponse ("assistant")
    #                  dans st.session_state.historique
