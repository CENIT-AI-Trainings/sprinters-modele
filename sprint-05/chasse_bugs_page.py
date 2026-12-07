# Chasse aux bugs · séance 5.1 · une page qui oublie tout
# La dev du club a écrit la page de son chatbot. Le testeur dit : « Elle oublie tout ! »
# 3 bugs, découverts l'un après l'autre.
import streamlit as st
from ia_cenit import demande

st.title("Le chatbot du club")

for message in st.session_state.historique:
    with st.chat_message(message["role"]):
        st.write(message["content"])

st.session_state.historique = []

question = st.chat_input("Écris ta question")
if question:
    reponse = demande(question, temperature=0.3, historique=st.session_state.historique[-6:])
    st.session_state.historique.append({"role": "user", "content": question})
    st.session_state.historique.append({"role": "assistant", "content": reponse})
    for message in st.session_state.historique:
        with st.chat_message(message["role"]):
            st.write(message["content"])
