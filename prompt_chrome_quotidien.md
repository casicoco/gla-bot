# Prompt quotidien pour Claude dans Chrome

À enregistrer dans l'extension Claude pour Chrome et à lancer une fois par jour (si ta version
propose les tâches programmées, programme-le chaque matin ; sinon, lance-le d'un clic).
Il lit la recherche mobile.de dans **ton** Chrome, comme si tu naviguais toi-même, et dépose
les nouvelles annonces sur la page de suivi, qui les fait analyser et prévient ta maman sur
Telegram.

Pour ajouter une recherche : ajoute son adresse dans la liste « Recherches à ouvrir ».

---

Tu m'aides à trouver une Mercedes GLA d'occasion pour ma mère. Une fois par jour, regarde les
nouvelles annonces de nos recherches et dépose-les sur notre page de suivi. Navigue
tranquillement, comme une personne : une page à la fois, en prenant le temps de lire.

Règles :
- Si une page affiche « Zugriff verweigert », « Access denied », un captcha ou une vérification
  anti-robot : arrête tout de suite, ne cherche pas à contourner, et dis-le-moi dans le résumé.
- Ne contacte aucun vendeur, ne remplis aucun formulaire de contact, ne crée aucun compte.
- 5 nouvelles annonces au maximum par jour.

Recherches à ouvrir (première page de résultats seulement) :
- mobile.de, recherche de Gaillard Auto (GLA 200 AMG, essence, blanc ou argent, 2024-2025,
  40 000 € max, toit panoramique, caméra 360°, attelage fixe) :
  https://www.mobile.de/fr/voiture/recherche.html?blt=ADAPTIVE_BENDING_LIGHTS&cn=DE&dam=false&ecol=WHITE&ecol=SILVER&fe=PANORAMIC_GLASS_ROOF&fe=KEYLESS_ENTRY&fr=2024%3A2025&ft=PETROL&isSearchRequest=true&ms=17200%3B231%3B%3BAMG&od=up&p=%3A40000&pa=CAM_360_DEGREES&pa=AUTOMATIC_PARKING&s=Car&sb=p&spc=CRUISE_CONTROL&st=DEALER&tct=TRAILER_COUPLING_FIX&tr=AUTOMATIC_GEAR&vc=Car

Étapes :
1. Ouvre https://casicoco.github.io/gla-bot/annonces.json et note les annonces déjà suivies
   (pour mobile.de, le numéro après « id= » dans le lien). Ouvre aussi
   https://casicoco.github.io/gla-bot/en_attente.json : ces liens-là sont à traiter en priorité.
2. Ouvre chaque recherche. Accepte le bandeau de cookies si besoin. Relève les annonces de la
   première page : titre, prix, année, kilométrage, couleur si visible, lien.
3. Garde les annonces qui ne sont pas déjà suivies. Laisse de côté celles qui ne sont visiblement
   pas un GLA 200 ou GLA 180 essence en finition AMG Line, ou pas blanches (un GLA 180 n'est
   intéressant que s'il a presque toutes les options). Ajoute les liens en attente de l'étape 1.
   Ajoute aussi les annonces déjà suivies dont le prix affiché a changé : les redéposer met leur
   fiche à jour. Au total, 5 au maximum.
4. Pour chacune : ouvre l'annonce, clique sur tous les « voir plus », « afficher plus »,
   « mehr anzeigen », « alle anzeigen », « Weiterlesen », puis récupère tout le texte de la page :
   caractéristiques, liste complète des équipements, description du vendeur.
5. Ouvre la page de suivi https://casicoco.github.io/gla-bot/ . Si tu vois le bouton
   « 🔑 Activer la modification sur cet ordinateur », arrête-toi et dis-moi d'activer la
   modification (ne cherche pas de clé). Sinon, pour CHAQUE annonce, l'une après l'autre :
   - dans la case « Coller le texte d'une annonce », colle le lien de l'annonce sur la première
     ligne, puis tout le texte de la page ;
   - clique sur « Ajouter ce texte », puis sur « Enregistrer » en bas de la page ;
   - attends le message « ✅ Enregistré » avant de passer à l'annonce suivante.
6. Termine par un résumé de quelques lignes : recherches ouvertes, annonces vues, nouvelles
   annonces déposées (titre, prix, lien), et tout blocage rencontré. L'analyse détaillée arrive
   toute seule sur Telegram.
