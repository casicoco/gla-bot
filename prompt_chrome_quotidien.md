# Tournée quotidienne Claude dans Chrome

À enregistrer dans l'extension Claude pour Chrome et à lancer une fois par jour. Elle lit, dans
ton Chrome, les sites que la recherche automatique ne peut pas lire (mobile.de, La Centrale,
leboncoin) et dépose les nouvelles annonces sur la page de suivi, qui les fait analyser et
prévient ta maman sur Telegram. AutoScout24 et Mercedes-Benz Occasions sont déjà lus
automatiquement chaque matin : inutile de les ajouter ici.

Pour ajouter une recherche : ajoute une ligne dans « Recherches à ouvrir ».

Avant de l'enregistrer dans l'extension, remplace les trois lignes « Coordonnées » par les
vraies (dans l'extension seulement : ce fichier est public, ne les écris pas ici).

---

TOURNÉE DU JOUR : MERCEDES GLA POUR MA MÈRE

Ce qu'on cherche : Mercedes GLA 200 essence, finition AMG Line, blanche, 2024 ou plus récente,
40 000 € maximum. Un GLA 180 essence AMG Line n'est intéressant que s'il a presque toutes les
options importantes (toit panoramique, caméra 360°, Pack Nuit, MULTIBEAM LED, Pack Premium…).
Facultatifs (bonus, ne font pas écarter une annonce) : volant chauffant, pneus 4 saisons, sièges
électriques, attelage.
Pas de diesel, pas d'hybride, pas de finition Progressive ou Style.

Règles, à respecter tout le long :
- Navigue tranquillement, comme une personne : une page à la fois, sans enchaîner trop vite.
- Si une page affiche « Zugriff verweigert », « Access denied », « accès refusé », un captcha ou
  une vérification anti-robot : quitte ce site tout de suite, sans chercher à contourner, passe
  au site suivant et note-le dans le résumé.
- Ne contacte un vendeur QUE pour envoyer un message validé sur la page de suivi (étape 0),
  avec exactement ce texte. Ne crée aucun compte, ne laisse aucune autre information.
- 5 annonces déposées au maximum par jour, tous sites confondus.

Recherches à ouvrir (première page de résultats seulement) :
1. mobile.de, recherche de Gaillard Auto (GLA 200 AMG, essence, blanc ou argent, 2024-2025,
   40 000 € max, toit panoramique, caméra 360° ; l'attelage n'est plus exigé) :
   https://www.mobile.de/fr/voiture/recherche.html?blt=ADAPTIVE_BENDING_LIGHTS&cn=DE&dam=false&ecol=WHITE&ecol=SILVER&fe=PANORAMIC_GLASS_ROOF&fe=KEYLESS_ENTRY&fr=2024%3A2025&ft=PETROL&isSearchRequest=true&ms=17200%3B231%3B%3BAMG&od=up&p=%3A40000&pa=CAM_360_DEGREES&pa=AUTOMATIC_PARKING&s=Car&sb=p&spc=CRUISE_CONTROL&st=DEALER&tr=AUTOMATIC_GEAR&vc=Car
2. La Centrale (France) :
   https://www.lacentrale.fr/listing?makesModelsCommercialNames=MERCEDES%3AGLA&energies=ess&yearMin=2024&priceMax=40000&sortBy=firstOnlineDateDesc
3. leboncoin (France) :
   https://www.leboncoin.fr/recherche?category=2&u_car_brand=MERCEDES-BENZ&u_car_model=MERCEDES-BENZ_Classe%20GLA&fuel=1&regdate=2024-max&price=min-40000&sort=time&order=desc
Pour La Centrale et leboncoin : si les filtres ne sont pas appliqués quand la page s'ouvre,
règle-les à la main (Mercedes GLA, essence, 2024 ou plus récente, 40 000 € maximum, les plus
récentes d'abord).

Coordonnées pour les formulaires de contact (à remplir dans l'extension) :
- Nom : <prénom et nom>
- E-mail : <adresse e-mail>
- Téléphone : <numéro, ou « ne pas indiquer »>

Étapes :
0. Messages aux vendeurs. Ouvre https://casicoco.github.io/gla-bot/annonces.json et cherche les
   annonces dont « message_vendeur » a le statut « a_envoyer ». Pour chacune :
   - ouvre le lien de l'annonce et le formulaire de contact du vendeur (« Contacter »,
     « E-Mail an Anbieter », « Nachricht senden »…) ;
   - écris le message exactement comme il a été validé. Si le site et le vendeur sont allemands,
     traduis-le fidèlement en allemand, sans rien ajouter, et mets le texte français en dessous ;
   - remplis seulement le nom, l'e-mail et, s'il est indiqué, le téléphone ci-dessus. Décoche les
     cases publicitaires ou de financement si elles sont cochées ;
   - envoie, puis ouvre https://casicoco.github.io/gla-bot/ , clique sur « Marquer comme envoyé »
     sur la fiche de cette annonce, puis sur « Enregistrer » en bas, et attends « ✅ Enregistré ».
   Si le formulaire demande un compte, un captcha ou autre chose que ces informations, n'envoie
   rien et note-le dans le résumé. Une annonce sans message validé : ne contacte pas le vendeur.
1. Ouvre https://casicoco.github.io/gla-bot/annonces.json et note les annonces déjà suivies
   (leur lien et leur prix ; pour mobile.de, le numéro après « id= »). Ouvre aussi
   https://casicoco.github.io/gla-bot/en_attente.json : ces liens sont à traiter en priorité.
2. Ouvre chaque recherche. Accepte le bandeau de cookies si besoin. Relève les annonces de la
   première page : titre, prix, année, kilométrage, couleur si visible, lien.
3. Choisis les annonces à déposer, 5 au maximum, dans cet ordre :
   a. les liens en attente de l'étape 1 ;
   b. les annonces déjà suivies dont le prix a changé (les redéposer met à jour leur fiche et
      affiche la baisse ou la hausse) ;
   c. les nouvelles annonces qui peuvent correspondre à ce qu'on cherche (laisse de côté celles
      qui ne sont visiblement pas blanches, pas essence, ou pas AMG Line).
4. Pour chacune : ouvre l'annonce, clique sur tous les « voir plus », « afficher plus »,
   « mehr anzeigen », « alle anzeigen », « Weiterlesen », puis récupère tout le texte de la page :
   caractéristiques, liste complète des équipements, description du vendeur.
5. Ouvre la page de suivi https://casicoco.github.io/gla-bot/ .
   - Si tu vois le bouton « 🔑 Activer la modification sur cet ordinateur », arrête-toi et
     demande-moi d'activer la modification (ne cherche pas de clé, ne m'en demande pas ici).
   - Sinon, pour CHAQUE annonce, l'une après l'autre : dans la case « Coller le texte d'une
     annonce », colle le lien sur la première ligne, puis tout le texte de la page ; clique sur
     « Ajouter ce texte », puis sur « Enregistrer » en bas ; attends « ✅ Enregistré » avant de
     passer à la suivante.
6. Termine par un résumé court :
   - messages envoyés aux vendeurs (annonce et vendeur), et ceux qui n'ont pas pu partir ;
   - sites ouverts, et ceux qui ont bloqué ;
   - annonces déposées (titre, prix, lien), en signalant les changements de prix ;
   - les points à vérifier avant d'appeler un vendeur, s'il y en a.
   L'analyse détaillée arrive toute seule sur Telegram.
