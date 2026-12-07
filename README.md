# Mon parcours AI Sprinters

Ce dépôt est le tien pour les 6 sprints : un dossier par sprint (`sprint-01/`, `sprint-02/`…).
À la fin du parcours, il devient ton portfolio.

## Ouvrir ton espace de code

1. Sur ce dépôt (le tien, pas celui de CENIT) : **Code** > **Codespaces** > **Create codespace**.
2. La première fois, attends quelques minutes : Python, les bibliothèques et l'IA du club s'installent.
3. Les fois suivantes : **Code** > **Codespaces**, puis clique sur ton codespace existant.

## Enregistrer ton travail sur GitHub

Icône **Source Control** (à gauche) > écris un message (« défi 1 terminé ») > **Commit** > **Sync Changes**.

## L'IA du club (Sprint 4)

Une IA gratuite tourne dans ton codespace : rien n'est envoyé ailleurs.

- Vérifier qu'elle répond : `python sprint-04/ia_cenit.py`
- Si elle ne répond pas : `ollama serve &` dans le terminal, puis réessaie.
- Si elle n'est pas installée : `bash .devcontainer/installer_ia.sh`

Dans ton code : `from ia_cenit import demande`, puis `print(demande("Bonjour !"))`.

## Jamais dans ce dépôt

Ton nom de famille, ton adresse, ton numéro, ta photo, un mot de passe ou une clé : tes programmes utilisent des personnages inventés.
