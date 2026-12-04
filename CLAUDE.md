# Site « Monsieur Mazunda » — monsieurmazunda.site

Toujours répondre en français.

## Contexte
- Site personnel statique (HTML/CSS/JS sans framework, contenu en JSON dans `content/`) d'Exaucé Mazunda, « Monsieur Mazunda » — enseignant, juriste, auteur (Bible, droit, entrepreneuriat).
- Dépôt GitHub : `exaucemazunda817/MON-SITE` (branche `main`), relié au projet Vercel `monsieur-mazunda` (id `prj_icZMHfII0tCukOfxqKe4nOQblovh`), équipe Vercel « MAZUNDA » (id `team_A7J72XMqVTSGMn7mLcnFScGP`, slug `mazunda`). Domaines : monsieurmazunda.site et www.monsieurmazunda.site (DNS Vercel).
- Le design vient du projet Claude Design « Monsieur Mazunda website mockups » (artifact `4922ba65-ccf6-42c2-b3bb-346d939b7881`), concept « Le Seuil ».

## Charte graphique (à respecter)
- Couleurs : Indigo `#2A2FBF` · Safran `#F5B731` · Lin `#F4EFE6` (fond) · Nuit `#14163F` (texte / fonds sombres).
- Polices : Bodoni Moda (titres, optical sizes) + Hanken Grotesk (texte), chargées depuis Google Fonts.
- Formes : arches (`border-radius: 999px 999px 16px 16px`), boutons `26px 26px 8px 8px`, rayures fines sur les bandes sombres.
- Signature de marque : « Enseignant · Juriste · Auteur ». Devise : « Partager, former, inspirer. »

## État au 27 novembre 2026
- Refonte « Le Seuil » **EN LIGNE** sur monsieurmazunda.site et www (commit de fusion `8ce7a3d`, déploiement `dpl_Cx6REvQdHn3B8RDz3y1CUCXGpkD6`). Le blocage de facturation Vercel (402) du 23/11 est levé.
- Copie de travail : ce dossier (`~/Documents/Mazunda/05-Site-Personnel/MON-SITE`). L'ancienne copie `~/Downloads/site-monsieur-mazunda` n'est plus utile.
- Contenu existant conservé (articles, vidéos YouTube, ressources, services, textes, liens réseaux, Formspree `xoeajrbn`, WhatsApp +243 828 516 026).
- `vercel.json` : en-têtes de sécurité (nosniff, X-Frame-Options SAMEORIGIN, Referrer-Policy, Permissions-Policy, HSTS), vérifiés en ligne.
- Publier : branche → push → vérifier l'aperçu Vercel (protégé par connexion : passer par `get_access_to_vercel_url`) → fusion dans `main` avec l'accord de Mazunda → Vercel déploie seul.
- À vérifier par Mazunda sur téléphone/Chrome : lecture des vidéos YouTube (le navigateur intégré de Claude ne charge pas YouTube) et envoi du formulaire de contact.

## Structure du code
- `css/style.css` : tout le design (variables de la charte en `:root`, responsive à 1180 / 1024 / 760 px).
- `js/main.js` : en-tête (thèmes clair / `dark` / `indigo`), menu mobile, pied de page, cartes (articles, vidéos, ressources), logo animé (`data-logo`), apparitions au défilement (`data-reveal` = "" | "arch" | "draw"), newsletter Formspree. `domainOf()` classe une catégorie en bible / droit / entre(preneuriat).
- `js/articles.js` : liste (recherche, filtres `?domaine=`), page article (sommaire auto, partage, encadré PDF, carte auteur). Le texte complet de « Pourquoi Dieu créa l'homme et la femme ? » est codé en dur dans `getArticleContent()`.
- `js/videos.js`, `js/resources.js`, `js/services.js` : pages correspondantes. `contact.html?demande=…` pré-remplit le message.
- Images : `assets/images/portrait-bureau.jpg` (868×1086, accueil + carte auteur), `assets/images/partage.jpg` (1200×630, image des aperçus WhatsApp/Facebook), `assets/images/studio.jpg` (500×666, trop petite : attend un original plus grand) ; logos dans `assets/brand/`. Original de la photo au bureau (1448×1086) rangé hors du site : `../sources-photos/`.
- Pour ajouter du contenu : modifier les JSON de `content/` (articles, videos, resources, services, portfolio), **puis lancer `python3 scripts/pages-partage.py`** : il crée `article-<slug>.html` et `video-<slug>.html` (vrais titre, résumé et image dans les balises de partage, que WhatsApp lit sans JavaScript) et refait `sitemap.xml`. Les cartes pointent vers ces pages ; `getUrlParam('slug')` lit le slug dans l'adresse. Si on oublie le script, `vercel.json` renvoie vers `article.html` / `video.html` (le site marche, l'aperçu WhatsApp est générique). Ne jamais modifier ces pages à la main : modifier `article.html` / `video.html` puis relancer le script.
- `.vercelignore` : `CLAUDE.md`, `scripts/` et `.claude/` ne sont pas publiés. `404.html` (avec `<base href="/">`) et `robots.txt` existent.
- **Cache** : les pages chargent `css/style.css` et `js/*.js` avec `?v=N` (v=23 au 04/12/2026). À chaque modification d'un CSS ou d'un JS, augmenter ce numéro sur les 9 pages (`sed -i '' 's/?v=23"/?v=24"/g' *.html 404.html`, puis relancer `python3 scripts/pages-partage.py`), sinon les visiteurs gardent l'ancienne version.
- **Échelle typographique** (audit du 04/12/2026, rapport `../audit-design-2026-12-04.md`) : n'utiliser pour le texte que les variables `--fs-label` 12, `--fs-small` 14, `--fs-ui` 16, `--fs-body` 18, `--fs-read` 19, `--fs-sub` 21, `--fs-title-xs` 24, `--fs-title-sm` 28, `--fs-title-md` 34, `--fs-title-lg` 44. Les titres fluides (`clamp`) et les chiffres décoratifs gardent leurs valeurs. Largeur de lecture : `--measure` (28em ≈ 70-75 caractères, mesuré). Une grille `.grid-3` de 2 cartes passe en 2 colonnes au-dessus de 1024 px.
- Compteurs de téléchargements masqués (27/11/2026) : la logique `trackDownload` / localStorage reste dans `js/main.js`, sans affichage.

## Choix faits pendant la refonte (à valider avec Exaucé)
- Page « Publications » et témoignages des maquettes non repris (contenus fictifs dans les maquettes).
- Section « Trois étapes simples » ajoutée sur Services, texte rédigé par Claude : à relire.
- Photo de l'événement non utilisée (site gardé léger) ; À propos utilise la photo studio.

## Problèmes connus
- (Réglé le 27/11/2026) Les 3 ressources sans fichier PDF (stratégie digitale, checklist SEO, calendrier éditorial) ont été retirées de `content/resources.json` à la demande de Mazunda. Pour en remettre une : déposer le PDF dans `assets/downloads/` puis ajouter sa fiche.
- `sitemap.xml` : généré par `scripts/pages-partage.py`.
