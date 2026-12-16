# Bot Telegram : vérification d'annonces Mercedes GLA

On envoie au bot une annonce (lien, texte copié ou captures d'écran) et il répond
critère par critère : ✅ présent, ❌ absent, ❓ doute (avec la question à poser au vendeur).
Chaque annonce est ajoutée à la page de suivi : https://casicoco.github.io/gla-bot/

- `criteres.py` : la liste des critères (facile à modifier)
- `lecteur.py` : ouvre la page dans Chrome, accepte les cookies, déplie les « voir plus »
- `suivi.py` : enregistre chaque annonce dans `docs/annonces.json` (la page de suivi)

## Page de suivi modifiable

Ouverte depuis le bot Telegram (bouton « 📋 Suivi des annonces », ou `/suivi`), la page
permet de marquer une voiture 👍 / 👎, de l'archiver (les doublons par exemple), d'ajouter
une note et de proposer un lien. Le bouton « Enregistrer » envoie les changements au bot,
qui les enregistre dans `docs/annonces.json` (champs `interet`, `archivee`, `note`).
Ouverte dans un navigateur normal, la page est en lecture seule. Les mêmes boutons
👍 / 👎 / 🗄 apparaissent aussi sous chaque nouvelle annonce dans Telegram.

## Modifier le suivi depuis un navigateur

Dans un navigateur normal, la page devient modifiable avec une clé GitHub entrée une fois
par ordinateur (bouton « 🔑 Activer la modification sur cet ordinateur »). La clé est un jeton
« fine-grained » limité au dépôt `gla-bot` avec la seule permission Actions (lecture et écriture).
« Enregistrer » lance le workflow `modifier.yml`, qui applique les changements et analyse les
liens proposés (résultat envoyé sur Telegram). La clé reste dans le navigateur de l'ordinateur.

## Recherche du jour (automatique)

Chaque matin vers 7 h 40, le workflow `.github/workflows/recherche.yml` ouvre les pages de
`recherches.txt` (AutoScout24 France et Allemagne), ignore les annonces déjà suivies et celles
dont le lien indique une autre couleur que le blanc, analyse les autres (8 au maximum), les
ajoute au tableau de suivi avec le badge « 🆕 Nouvelle » (les « À écarter » vont directement
dans les archives) et envoie un récapitulatif Telegram s'il y a du nouveau.

Lancer une recherche tout de suite :

```bash
gh workflow run recherche.yml --repo casicoco/gla-bot
```

## Fonctionnement

Le bot tourne en continu sur GitHub Actions (`.github/workflows/bot.yml`).
mobile.de bloque les serveurs : quand un lien ne s'ouvre pas, le bot le met
**en attente** (`docs/en_attente.json`, visible sur la page de suivi et avec `/attente`
dans Telegram). On les traite ensuite depuis l'ordinateur de la maison, dont la
connexion est acceptée par mobile.de. Les réponses arrivent sur Telegram comme d'habitude.

## Traiter les liens en attente (ordinateur de la maison)

Première fois seulement (Mac ou Linux) :

```bash
gh repo clone casicoco/gla-bot ~/gla-bot
cd ~/gla-bot && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python -m playwright install chromium
cp .env.example .env
```

Remplir `.env` (mêmes clés que sur GitHub, garder `NAVIGATEUR=chrome`).
Sur Windows, remplacer `.venv/bin/` par `.venv\Scripts\`.

Ensuite, à chaque fois :

```bash
cd ~/gla-bot && git pull && .venv/bin/python traiter_attente.py
```

Le script s'arrête tout seul quand tous les liens sont traités. Le bot sur GitHub peut
continuer à tourner pendant ce temps.

## Chercher de nouvelles annonces (ordinateur de la maison)

`recherches.txt` contient les pages de résultats à surveiller (mobile.de, AutoScout24…).
La commande ouvre chaque recherche, analyse les annonces pas encore suivies (10 au maximum),
les ajoute au tableau de suivi et envoie un récapitulatif sur Telegram :

```bash
cd ~/gla-bot && git pull && .venv/bin/python rechercher.py
```

Ou, dans une session Claude sur l'ordinateur : « cherche de nouvelles annonces ».

## Astuce

Si un site bloque même depuis la maison, le lien reste en attente : il suffit alors
d'envoyer des captures d'écran de l'annonce ou de copier-coller son texte.
