# Défi 1 · ma première page · séance 5.1
# Lance-la dans le terminal :  streamlit run defi1_page.py
# puis ouvre le port 8501 (« Ouvrir dans le navigateur »).
import streamlit as st
from ia_cenit import demande

st.title("Ma première page")      # TODO 1 : un titre sur TON thème
st.write("Pose une question à l'IA du club.")

# TODO 2 : une zone de texte
#          question = st.text_input("Ta question")

# TODO 3 : un bouton qui répond
#          if st.button("Envoyer") and question:
#              reponse = demande(question, temperature=0.3)
#              st.write(reponse)

# TODO 4 : compte les clics, puis clique 3 fois. Que vois-tu ?
clics = 0
# dans le if du bouton :  clics = clics + 1
st.write("Nombre de clics :", clics)
