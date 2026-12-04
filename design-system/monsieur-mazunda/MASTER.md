# Monsieur Mazunda — système de design « La Lampe » (refonte du 04/12/2026)

Remplace « Le Seuil ». Base voulue par Mazunda : One Love (associationonelove.org) et Gospel Nation
(eglisegospelnation.com). Idée directrice : la lampe allumée sur son bureau (photo d'accueil) et
Psaume 119:105, « Ta parole est une lampe à mes pieds ». Une lumière or dans la nuit.

## Ce qu'on garde des deux sites de référence
- En-tête flottant en pilule sombre floutée, bouton or à droite.
- Grand héros photo, voile sombre du côté du texte, très grand titre serif.
- Boutons pilule or + bouton pilule contour clair.
- Sections crème avec cartes blanches arrondies ; bandes sombres.
- Bandeau défilant (marquee), trait de pinceau tracé sous un mot, compteurs animés,
  petite intro de marque au premier chargement.

## Ce qui le distingue d'eux
- Nuit bleu-encre de la charte (#0E1033) au lieu du noir chaud : la photo chaude ressort par contraste.
- Polices différentes : Piazzolla (titres, axe de taille optique) + Source Sans 3 (texte).
  Recommandées par Adobe Fonts, libres et servies par Google Fonts (pas de kit Adobe nécessaire).
- Le monogramme animé existant sert d'intro.

## Couleurs (tokens `:root`)
| Rôle | Nom | Hex |
|---|---|---|
| Fond sombre principal | Nuit | #0E1033 |
| Surface sombre 2 | Nuit-2 | #181B47 |
| Accent lumière | Safran (or) | #F5B731 |
| Or lisible sur crème | Or-encre | #8C5A00 |
| Fond clair | Crème | #F6F1E7 |
| Fond alterné | Sable | #ECE3D2 |
| Liens / marque | Indigo | #2A2FBF (rare) |

## Typographie
- Titres : Piazzolla 500–600, opsz auto ; display 56→120 px fluide ; interlignage 1.0–1.1.
- Texte : Source Sans 3 400/600 ; 18 px (16 px mobile) ; interlignage 1.6 ; 65–75 caractères.
- Échelle (inchangée, variables `--fs-*`) : 12 · 14 · 16 · 18 · 19 · 21 · 24 · 28 · 34 · 44.

## Formes
- Boutons : pilule (`--btn-r`). Cartes : 20 px (`--r-lg`). Grands blocs : 28 px (`--arch`).
- Plus d'arches (abandonnées avec « Le Seuil »).

## Mise en page de l'accueil
```
[ pilule : logo ............ Articles Vidéos Ressources Services À propos  (Me contacter) ]
+------------------------------------------+-------------------------------+
| NUIT                                     |  PHOTO bureau (lampe), plein  |
| Enseignant, juriste, auteur              |  bord, voile depuis la gauche |
| Partager,                                |                               |
| former,                                  |                               |
| inspirer. (trait de pinceau or)          |                               |
| texte court                              |                               |
| (Lire mes articles) (Voir les formations)|   [carte : Nouvel article]    |
+------------------------------------------+-------------------------------+
| bandeau défilant or : Bible ✦ Droit ✦ Entrepreneuriat ✦ ...              |
+--------------------------------------------------------------------------+
CRÈME : trois portes (cartes blanches, icône dans un rond or)
CRÈME : dernier article (couverture réelle) + cartes
NUIT : formations vidéo (miniatures YouTube)
SABLE : ressources
NUIT : qui suis-je (photo studio, compteurs animés)
CRÈME : lettre (carte blanche)
NUIT : pied de page
```
Alignement : texte aligné à gauche partout, sauf la lettre (centrée).

## Mouvement (sans bibliothèque externe)
- Un seul moment orchestré : intro du monogramme (une fois par session, ≤ 1,4 s, touche/clic pour passer),
  puis le héros : photo qui se pose (zoom 1.06 → 1), lignes du titre qui montent, trait de pinceau tracé.
- Ensuite discret : apparitions au défilement, bandeau défilant (s'arrête au survol), compteurs.
- `prefers-reduced-motion`, économie de données et 2G : tout est coupé ou réduit.
- GSAP et Lenis non installés : le même rendu s'obtient en CSS/JS natif, sans téléchargement ni
  dépendance (le défilement « fluide » de Lenis gêne aussi la lecture au clavier).
