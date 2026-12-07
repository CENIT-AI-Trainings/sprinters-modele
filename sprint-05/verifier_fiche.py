# Séance 5.3 · Défi 1 : le programme relecteur.
# Il vérifie la FORME de ta fiche projet. Le fond, c'est le formateur et ton camarade.
# Lance :  python verifier_fiche.py            (vérifie fiche_projet.md)
#     ou :  python verifier_fiche.py fiche_vide.md
import sys

RUBRIQUES = ["À qui il sert", "Ce qu'il sait faire", "Ses données", "Ses limites", "Comment on saura que ça marche"]
ROLES = ["[IA]", "[programme]", "[humain]"]


def lire_fiche(chemin):
    """Renvoie {titre de rubrique: ses lignes}, sans les lignes d'aide <!-- -->."""
    rubriques, titre = {}, None
    for ligne in open(chemin, encoding="utf-8"):
        ligne = ligne.strip()
        if ligne.startswith("## "):
            titre = ligne[3:].split(". ", 1)[-1]
            rubriques[titre] = []
        elif titre and ligne and not ligne.startswith("<!--") and ligne != "-":
            rubriques[titre].append(ligne)
    return rubriques


def verifier(rubriques):
    problemes = []
    for nom in RUBRIQUES:
        if not rubriques.get(nom):
            problemes.append("La rubrique « " + nom + " » est vide.")
    if "tout le monde" in " ".join(rubriques.get("À qui il sert", [])).lower():
        problemes.append("« À tout le monde », c'est personne : nomme un groupe précis.")
    fonctions = [l for l in rubriques.get("Ce qu'il sait faire", []) if l.startswith("- ")]
    # TODO : si ta fiche a PLUS DE 3 fonctionnalités, ajoute un problème à la liste,
    #        avec le nombre trouvé : len(fonctions).
    for f in fonctions:
        if not any(r in f for r in ROLES):
            problemes.append("Qui fait « " + f[2:] + " » ? Ajoute [IA], [programme] ou [humain].")
    limites = " ".join(rubriques.get("Ses limites", [])).lower()
    if limites.strip(" .") in ("aucune", "aucun", "rien"):
        problemes.append("Tout chatbot a des limites : écris ce qu'il ne fait pas, et ce qu'il répond alors.")
    tests = [l for l in rubriques.get("Comment on saura que ça marche", []) if "→" in l or "->" in l]
    if len(tests) < 3:
        problemes.append("Il faut 3 questions test « question → réponse attendue » ; j'en trouve " + str(len(tests)) + ".")
    return problemes


chemin = sys.argv[1] if len(sys.argv) > 1 else "fiche_projet.md"
problemes = verifier(lire_fiche(chemin))
print("Fiche :", chemin)
for p in problemes:
    print("  ✗", p)
if problemes:
    print(len(problemes), "problème(s) à corriger.")
else:
    print("  ✓ La forme est bonne. Le fond, c'est le formateur qui le valide.")
