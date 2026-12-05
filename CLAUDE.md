# Site « Monsieur Mazunda » — monsieurmazunda.site

Toujours répondre en français.

## Contexte
- Site personnel statique (HTML/CSS/JS sans framework, contenu en JSON dans `content/`) d'Exaucé Mazunda, « Monsieur Mazunda » — juriste, formateur, entrepreneur, écrivain (Bible, droit, entrepreneuriat).
- Dépôt GitHub : `exaucemazunda817/MON-SITE` (branche `main`), relié au projet Vercel `monsieur-mazunda` (id `prj_icZMHfII0tCukOfxqKe4nOQblovh`), équipe Vercel « MAZUNDA » (id `team_A7J72XMqVTSGMn7mLcnFScGP`, slug `mazunda`). Domaines : monsieurmazunda.site et www.monsieurmazunda.site (DNS Vercel).
- Le design vient du projet Claude Design « Monsieur Mazunda website mockups » (artifact `4922ba65-ccf6-42c2-b3bb-346d939b7881`), concept « Le Seuil ».

## Charte graphique (à respecter) — « La Lampe » depuis le 04/12/2026
- Détail complet : `design-system/monsieur-mazunda/MASTER.md` (non publié). Base voulue par Mazunda : One Love et Gospel Nation.
- Couleurs : Nuit `#14163F` (fonds sombres, texte) · Safran `#F5B731` (or, boutons) · Crème `#F6F1E7` (fond) · Sable `#ECE3D2` · or lisible sur clair `--accent #8C5A00` · Indigo `#2A2FBF` (rare).
- Polices : Piazzolla (titres) + Source Sans 3 (texte), Google Fonts (recommandées par Adobe Fonts).
- Formes : boutons pilule, cartes 20 px, grands blocs 28 px (les variables `--arch*` gardent leur nom mais ne sont plus des arches). En-tête : pilule sombre flottante (fixe). Accueil : héros photo du bureau (`assets/images/hero-bureau-*.jpg`, original dans `../sources-photos/`), bandeau défilant avec bouton pause, intro du monogramme une fois par visite (`intro-on` posé dans le `<head>` d'index.html). Compteurs de l'accueil retirés le 05/12/2026 (chiffres trop petits ; code récupérable au commit `a46acf8`, à remettre quand le contenu aura grandi). Page `confidentialite.html` (pied de page + formulaires) : à mettre à jour si le site ajoute un service, une mesure d'audience ou un stockage.
- Ancienne charte « Le Seuil » (Bodoni Moda, Hanken Grotesk, arches) : abandonnée, Mazunda ne l'aimait pas. Les couvertures d'articles (`scripts/couvertures.py`) gardent Bodoni pour l'instant.
- Signature de marque : « Juriste · Formateur · Entrepreneur · Écrivain » (choix de Mazunda du 05/12/2026, qui remplace « Enseignant · Juriste · Auteur »). Les logos horizontaux n'ont plus de ligne de signature (retirée le 05/12/2026, même choix) : la signature s'écrit en texte à côté. Devise : « Partager, former, inspirer. »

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
- Images : `assets/images/portrait-bureau.jpg` (868×1086, accueil + carte auteur), `assets/images/partage.jpg` (1200×630, image des aperçus WhatsApp/Facebook), `assets/images/studio.jpg` (1200×1600, avec variantes 900 et 600) ; logos dans `assets/brand/`. Original de la photo au bureau (1448×1086) rangé hors du site : `../sources-photos/`.
- Pour ajouter du contenu : modifier les JSON de `content/` (articles, videos, resources, services, portfolio), **pour un article, lancer d'abord `python3 scripts/couvertures.py`** (crée sa couverture 1200×630 aux couleurs de la charte dans `assets/images/couvertures/<slug>.jpg`, dessinée en HTML et photographiée par Google Chrome invisible ; `--refaire` pour tout refaire ; si une illustration existe dans `scripts/images-couvertures/<slug>.jpg` — dossier non publié —, elle sert de fond avec dégradé sombre à gauche, titre et nom « Exaucé Mazunda » ; Mazunda veut une illustration fidèle au **contenu** de l'article, pas une image générique : lire l'article avant de choisir), **puis lancer `python3 scripts/pages-partage.py`** (met la couverture dans l'aperçu WhatsApp/Facebook, sinon `partage.jpg`) : il crée `article-<slug>.html` et `video-<slug>.html` (vrais titre, résumé et image dans les balises de partage, que WhatsApp lit sans JavaScript) et refait `sitemap.xml`. Les cartes pointent vers ces pages ; `getUrlParam('slug')` lit le slug dans l'adresse. Si on oublie le script, `vercel.json` renvoie vers `article.html` / `video.html` (le site marche, l'aperçu WhatsApp est générique). Ne jamais modifier ces pages à la main : modifier `article.html` / `video.html` puis relancer le script.
- `.vercelignore` : `CLAUDE.md`, `scripts/`, `.claude/` et `design-system/` ne sont pas publiés.
- Données structurées (JSON-LD) : Person + WebSite dans index.html, ProfilePage dans about.html, BlogPosting / VideoObject ajoutés par `scripts/pages-partage.py` dans les pages générées. `404.html` (avec `<base href="/">`) et `robots.txt` existent.
- **Cache** : les pages chargent `css/style.css` et `js/*.js` avec `?v=N` (v=29 au 05/12/2026). À chaque modification d'un CSS ou d'un JS, augmenter ce numéro sur toutes les pages (`sed -i '' 's/?v=27"/?v=28"/g' *.html 404.html`, puis relancer `python3 scripts/pages-partage.py`), sinon les visiteurs gardent l'ancienne version.
- **Échelle typographique** (audit du 04/12/2026, rapport `../audit-design-2026-12-04.md`) : n'utiliser pour le texte que les variables `--fs-label` 12, `--fs-small` 14, `--fs-ui` 16, `--fs-body` 18, `--fs-read` 19, `--fs-sub` 21, `--fs-title-xs` 24, `--fs-title-sm` 28, `--fs-title-md` 34, `--fs-title-lg` 44. Les titres fluides (`clamp`) et les chiffres décoratifs gardent leurs valeurs. Largeur de lecture : `--measure` (28em ≈ 70-75 caractères, mesuré). Une grille `.grid-3` de 2 cartes passe en 2 colonnes au-dessus de 1024 px.
- **Rayons d'angle** (2e audit du 04/12/2026) : uniquement les variables `--r-xs` 2, `--r-sm` 6, `--r-md` 12, `--r-lg` 16, `--r-pill`, `--r-round` (cercle), `--arch` (grande arche), `--arch-open` (arche ouverte), `--arch-sm` (petite arche sur un carré), `--btn-r` (bouton 56 px), `--btn-r-sm` (bouton 44-46 px). Plus aucune valeur en dur.
- **Pas de style écrit dans le HTML ou le JS** (`style="…"`) ni de couleur en dur : utiliser une classe de `style.css` et les variables de `:root`. Le monogramme animé (`mountLogo`, js/main.js) lit ses couleurs dans `:root` (`--indigo-450`, `--indigo-500`, `--violet`, `--safran-pale`, `--safran-50`…). Seules exceptions : `theme-color` dans le `<head>` et le blanc du masque SVG du logo.
- **Articles** : colonne de lecture `--measure-read` (600 px ≈ 73-76 caractères, mesuré à toutes les largeurs). Le chapô suit `--measure`.
- **Titres** : le pied de page utilise des `<h2>` (pas de saut H2 → H4). Les pages Articles et Services ont un H2 caché (`.sr-only`) avant leurs cartes.
- **Photo studio** : `studio.jpg` (1200×1600), `studio-900.jpg`, `studio-600.jpg` avec `srcset`, plus une version WebP de chacune (`<picture>`, 25 % plus légère ; idem `hero-bureau-*.webp`, 55 % plus légère). Si une photo change, refaire aussi ses `.webp` (Pillow, qualité 78). Original 1920×2560 rangé dans `../sources-photos/studio-original-1920x2560.jpg` (copie de `/Volumes/Storage/MON SITE/assets/images/6ddad15f-….JPG`).
- Compteurs de téléchargements masqués (27/11/2026) : la logique `trackDownload` / localStorage reste dans `js/main.js`, sans affichage.

## Choix faits pendant la refonte (à valider avec Exaucé)
- Page « Publications » et témoignages des maquettes non repris (contenus fictifs dans les maquettes).
- Section « Trois étapes simples » ajoutée sur Services, texte rédigé par Claude : à relire.
- Photo de l'événement non utilisée (site gardé léger) ; À propos utilise la photo studio.

- **Voix de marque** : guide dans `.claude/brand-voice-guidelines.md` (non publié), tiré de CONTEXT.md. Pas de « N'hésitez pas », « Découvrez », « passer à un autre niveau », triades décoratives ; ne rien promettre que le site ne fait pas (ex. désinscription « en un clic »).
- **Pré-rendu** : `scripts/pages-partage.py` écrit aussi le texte des pages vidéo dans le HTML (sans le lecteur YouTube, ajouté par le JS) et ajoute un fil d'Ariane (BreadcrumbList) au JSON-LD des articles et vidéos. Descriptions ≤ 158 caractères.
- **Bouton WhatsApp flottant** : caché sur l'accueil tant qu'on est dans le héros (classe `past-hero` posée par `initLayout`).
- **Maquettes Figma** : fichier « Monsieur Mazunda — maquettes La Lampe » (`60PJqO50m9YqhlStG4ExcT`) : accueil bureau + mobile, article, services, importés le 04/12/2026.

## Contenu au 4 décembre 2026
- Un seul article publié, à la demande de Mazunda : « Pourquoi Dieu créa l'homme et la femme ? ». « Les bases du personal branding » et « Intelligence artificielle : quelles opportunités… » ont été retirés (texte récupérable dans l'historique Git, commit `e646355`). Leurs anciennes adresses `article-<slug>.html` redirigent vers `articles.html` (`redirects` dans `vercel.json`).

## Problèmes connus
- (Réglé le 27/11/2026) Les 3 ressources sans fichier PDF (stratégie digitale, checklist SEO, calendrier éditorial) ont été retirées de `content/resources.json` à la demande de Mazunda. Pour en remettre une : déposer le PDF dans `assets/downloads/` puis ajouter sa fiche.
- `sitemap.xml` : généré par `scripts/pages-partage.py`.
