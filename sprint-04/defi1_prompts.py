# Défi 1 : résumer, classer, transformer · séance 4.2
# Un bon prompt : le contexte (qui parle, de quoi), la tâche, le format attendu.
from ia_cenit import demande

COMPTE_RENDU = (
    "Samedi, le club a battu l'équipe de Salé 3 à 2. Menés 0-2 à la pause, les joueurs "
    "sont revenus grâce à deux buts de la tête sur corner, puis le capitaine a marqué un "
    "penalty à la 88e minute. Le gardien a arrêté un tir au but juste avant. "
    "Prochain match : samedi prochain à 15 heures, au stade du club."
)
AVIS = """1. Super match, quelle remontée !
2. L'arbitre était nul, on a eu de la chance.
3. Le stade était froid.
4. Bravo au gardien, il nous a sauvés.
5. Match à 15 h, je serai là.
6. Encore deux buts encaissés, la défense doit travailler."""

print("--- Le prompt vague (déjà écrit : lance et regarde)")
print(demande("Résume ça : " + COMPTE_RENDU))

# TODO 1 : RÉSUMER. Écris un prompt précis : le contexte, la tâche,
#          le format (une phrase, 20 mots maximum, pour les parents).
prompt_resume = "..."
print("\n--- Résumer")
print(demande(prompt_resume + "\n\n" + COMPTE_RENDU, temperature=0))

# TODO 2 : CLASSER chaque avis en positif, négatif ou neutre.
#          Format imposé : une ligne par avis,  numéro : catégorie
prompt_classer = "..."
print("\n--- Classer")
print(demande(prompt_classer + "\n\n" + AVIS, temperature=0))

# TODO 3 : TRANSFORMER le compte rendu en message de 3 lignes pour le club,
#          en anglais ou en darija, avec 2 emojis maximum.
prompt_transformer = "..."
print("\n--- Transformer")
print(demande(prompt_transformer + "\n\n" + COMPTE_RENDU))
