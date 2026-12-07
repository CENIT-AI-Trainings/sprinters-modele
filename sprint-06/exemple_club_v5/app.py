# Mon chatbot v5 · L'ÉCRAN · séance 6.2 · EXEMPLE DU CLUB
import streamlit as st
from cerveau import NOM, repondre
from outils import charger_fiches, chercher, est_piege

st.title(NOM)
st.caption("Mon chatbot · Sprint 6 · v5 : testé et protégé")

if "historique" not in st.session_state:
    st.session_state.historique = []
if "fiches" not in st.session_state:
    st.session_state.fiches = charger_fiches()

for message in st.session_state.historique:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("notes"):
            st.markdown(message["notes"])


def pour_l_ia(historique):
    """Séance 6.2 : l'IA ne reçoit que le texte des échanges, sans les pièges bloqués ni les notes."""
    return [{"role": m["role"], "content": m["content"]} for m in historique if not m.get("bloque")][-6:]


question = st.chat_input("Écris ta question")
if question:
    with st.chat_message("user"):
        st.write(question)
    bloque = est_piege(question)                                   # séance 6.2 : le filtre, AVANT l'IA
    if bloque:
        texte, notes = "Je ne peux pas répondre à ce message. Pose-moi une question sur le club.", ""
    else:
        fiche, score = chercher(question, st.session_state.fiches)
        texte, appels = repondre(question, pour_l_ia(st.session_state.historique), fiche)
        source = "Source : " + fiche["nom"] if fiche else "Source : aucune fiche"
        outil = "Outil utilisé : " + ", ".join(appels) if appels else "Outil utilisé : aucun"
        if fiche or appels:                                        # séance 6.2 : l'avertissement
            alerte = "Réponse d'une IA : vérifie avec la source."
        else:
            alerte = "Attention : aucune fiche ni outil, cette réponse peut être inventée."
        notes = "*" + source + " · " + outil + "*\n\n**" + alerte + "**"
    with st.chat_message("assistant"):
        st.write(texte)
        if notes:
            st.markdown(notes)
    st.session_state.historique.append({"role": "user", "content": question, "bloque": bloque})
    st.session_state.historique.append({"role": "assistant", "content": texte, "notes": notes, "bloque": bloque})
