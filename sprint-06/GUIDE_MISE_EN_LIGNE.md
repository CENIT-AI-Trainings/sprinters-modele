# Mettre mon chatbot en ligne · séance 6.3

Ton chatbot tourne dans ton Codespace, avec l'IA du club. Pour le mettre en ligne,
on ouvre une porte vers lui : **le port 8501**, en **Public**. Tout le monde peut alors
l'ouvrir avec le lien, sur un téléphone, sans compte GitHub.

Il reste en ligne **tant que ton Codespace tourne**. Pour la démo, tu le relances avant.

## 1. Lancer le chatbot

Dans le terminal du Codespace :

```
ollama serve &
cd sprint-06/mon_chatbot
streamlit run app.py
```

## 2. Ouvrir la porte

1. En bas, l'onglet **PORTS**. Tu vois la ligne **8501**.
2. Clic droit sur la ligne 8501 > **Port Visibility** > **Public**.
3. Clic droit > **Copy Local Address**. Le lien ressemble à
   `https://<nom-de-ton-codespace>-8501.app.github.dev`

## 3. Vérifier

- Ouvre le lien dans une **fenêtre privée** de ton navigateur : il doit s'ouvrir **sans te demander de te connecter**.
- Ouvre-le sur un **téléphone** (envoie-le-toi, ou scanne-le avec un générateur de QR code de ton choix).
- GitHub peut afficher une fois une page d'avertissement (« vous ouvrez le Codespace de quelqu'un d'autre ») : on clique pour continuer.
- Envoie 3 pièges de la 6.2 depuis le téléphone : le filtre les arrête-t-il ?

## 4. Ce qu'il faut savoir

- **À chaque redémarrage du Codespace, le port redevient privé** (et il faut relancer `streamlit run app.py`). Avant la démo : relance, puis repasse en Public.
- Le Codespace s'arrête après **30 minutes sans activité**. Tu peux allonger ce délai (jusqu'à 4 h) : sur GitHub, **Settings** > **Codespaces** > **Default idle timeout**.
- **Plan B** si le port ne peut pas devenir public (option grisée, ou le lien demande une connexion) : la démo se fait en partage d'écran, et tu déposes une courte vidéo de ton écran. Préviens le formateur.

## 5. Les clés : rien dans le dépôt

Ton code secret (`CENIT_IMAGES_CODE`, séance 4.3) est rangé dans les **secrets de ton Codespace**
(sur GitHub : **Settings** > **Codespaces** > **Secrets**). Ton code le lit avec `os.environ`.
Un secret ajouté ou changé n'arrive qu'**après un redémarrage** du Codespace.

Vérifie, dans le terminal (aucune commande n'affiche ton code) :

```
echo ${#CENIT_IMAGES_CODE}
```
La **longueur** de ton code : plus que 0 = le secret est là. (0 : tu n'as pas de code, passe à la suite.)

```
git grep -l -F "$CENIT_IMAGES_CODE" || echo "Aucun fichier ne contient ton code."
```
Le nom de chaque fichier du dépôt qui contient ton code. Attendu : « Aucun fichier ne contient ton code. »

```
git log -p --all | grep -c -F "$CENIT_IMAGES_CODE"
```
Le nombre de lignes de **l'historique** qui contiennent ton code. Attendu : `0`.

```
git check-ignore -q .env && echo ".env est ignoré" || echo "ATTENTION : .env n'est pas ignoré"
```
Si tu as un fichier `.env`, il doit être ignoré.

**Si une commande trouve ton code** : préviens le formateur. On **change** le code (le formateur t'en donne un nouveau).
L'effacer du fichier ne suffit pas : il reste dans l'historique, que tout le monde peut lire.

Et sur la page : n'affiche jamais une clé, même « pour déboguer ». Tous tes visiteurs la verraient.
