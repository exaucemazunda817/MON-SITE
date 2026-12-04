#!/usr/bin/env python3
"""Crée une page HTML fixe par article et par vidéo, pour les aperçus WhatsApp / Facebook.

WhatsApp et Facebook ne lisent pas le JavaScript : ils ne voient que les balises <meta>
écrites dans le fichier HTML. Ce script copie article.html et video.html en
article-<slug>.html et video-<slug>.html, avec le vrai titre, le résumé et l'image
de chaque contenu, puis refait sitemap.xml.

À relancer après chaque ajout ou modification dans content/articles.json ou
content/videos.json :

    python3 scripts/pages-partage.py

Si on oublie, le site marche quand même (vercel.json renvoie vers article.html),
mais l'aperçu WhatsApp du nouveau contenu sera générique.
"""
import glob
import html
import json
import os
import re

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://monsieurmazunda.site/'
MARQUE = '<!-- Page générée par scripts/pages-partage.py : ne pas modifier à la main -->'


def attr(texte):
    return html.escape(texte, quote=True)


def court(texte, n=200):
    texte = re.sub(r'\s+', ' ', texte).strip()
    return texte if len(texte) <= n else texte[: n - 1].rsplit(' ', 1)[0] + '…'


def remplacer_meta(page, titre, description, url, image=None, image_l=None, image_h=None, donnees=None):
    regles = [
        (r'<title>.*?</title>', f'<title>{html.escape(titre)} — Monsieur Mazunda</title>'),
        (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{attr(description)}">'),
        (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{attr(titre)}">'),
        (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{attr(description)}">'),
        (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
    ]
    if image:
        regles += [
            (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{attr(image)}">'),
            (r'<meta property="og:image:width" content="[^"]*">', f'<meta property="og:image:width" content="{image_l}">'),
            (r'<meta property="og:image:height" content="[^"]*">', f'<meta property="og:image:height" content="{image_h}">'),
        ]
    for motif, valeur in regles:
        page, n = re.subn(motif, lambda _m: valeur, page, count=1)
        if n != 1:
            raise SystemExit(f'Balise introuvable dans le modèle : {motif}')
    page = page.replace('<meta name="twitter:card" content="summary_large_image">',
                        f'<meta name="twitter:card" content="summary_large_image">\n  <link rel="canonical" href="{url}">', 1)
    if donnees:
        # Données structurées (schema.org) lues par Google, sans JavaScript
        bloc = json.dumps(donnees, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        page = page.replace('</head>', f'  <script type="application/ld+json">{bloc}</script>\n</head>', 1)
    return page.replace('<!DOCTYPE html>', '<!DOCTYPE html>\n' + MARQUE, 1)


AUTEUR = {'@type': 'Person', '@id': SITE + '#personne', 'name': 'Exaucé Mazunda', 'url': SITE}


def schema_article(a, url, image):
    d = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['title'],
         'description': court(a.get('excerpt', '')), 'url': url, 'mainEntityOfPage': url, 'inLanguage': 'fr',
         'author': AUTEUR, 'publisher': AUTEUR, 'articleSection': a.get('category', '')}
    if image:
        d['image'] = image
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', a.get('date', '')):
        d['datePublished'] = d['dateModified'] = a['date']
    return d


def schema_video(v, url):
    d = {'@context': 'https://schema.org', '@type': 'VideoObject', 'name': v['title'],
         'description': court(v.get('description', '') or v['title']), 'url': url, 'inLanguage': 'fr',
         'embedUrl': v.get('embedUrl', ''), 'author': AUTEUR}
    if v.get('thumbnail'):
        d['thumbnailUrl'] = v['thumbnail']
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', v.get('date', '')):
        d['uploadDate'] = v['date']
    m = re.fullmatch(r'(?:(\d+):)?(\d+):(\d{2})', v.get('duration', '') or '')
    if m:
        d['duration'] = f"PT{int(m.group(1) or 0)}H{int(m.group(2))}M{int(m.group(3))}S"
    return d


def main():
    os.chdir(RACINE)
    # Supprimer les anciennes pages générées (contenu retiré ou renommé)
    for f in glob.glob('article-*.html') + glob.glob('video-*.html'):
        with open(f, encoding='utf-8') as h:
            if MARQUE in h.read(300):
                os.remove(f)

    modele_a = open('article.html', encoding='utf-8').read()
    modele_v = open('video.html', encoding='utf-8').read()
    articles = json.load(open('content/articles.json', encoding='utf-8'))
    videos = json.load(open('content/videos.json', encoding='utf-8'))
    pages = []

    for a in articles:
        nom = f"article-{a['slug']}.html"
        # Couverture créée par scripts/couvertures.py (sinon : image générique partage.jpg)
        couverture = f"assets/images/couvertures/{a['slug']}.jpg"
        image = SITE + couverture if os.path.exists(couverture) else None
        page = remplacer_meta(modele_a, a['title'], court(a['excerpt']), SITE + nom,
                              image, 1200 if image else None, 630 if image else None,
                              schema_article(a, SITE + nom, image))
        open(nom, 'w', encoding='utf-8').write(page)
        pages.append((nom, a.get('date', ''), 'monthly', '0.7'))

    for v in videos:
        nom = f"video-{v['slug']}.html"
        image = v.get('thumbnail') or None
        page = remplacer_meta(modele_v, v['title'], court(v.get('description', '')), SITE + nom,
                              image, 1280 if image else None, 720 if image else None,
                              schema_video(v, SITE + nom))
        open(nom, 'w', encoding='utf-8').write(page)
        pages.append((nom, v.get('date', ''), 'monthly', '0.6'))

    fixes = [('', 'weekly', '1.0'), ('about.html', 'monthly', '0.8'), ('articles.html', 'weekly', '0.9'),
             ('videos.html', 'weekly', '0.9'), ('resources.html', 'weekly', '0.9'),
             ('services.html', 'monthly', '0.8'), ('contact.html', 'monthly', '0.7')]
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for chemin, freq, prio in fixes:
        lignes += ['  <url>', f'    <loc>{SITE}{chemin}</loc>', f'    <changefreq>{freq}</changefreq>',
                   f'    <priority>{prio}</priority>', '  </url>']
    for chemin, date, freq, prio in pages:
        lignes += ['  <url>', f'    <loc>{SITE}{chemin}</loc>']
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', date or ''):
            lignes.append(f'    <lastmod>{date}</lastmod>')
        lignes += [f'    <changefreq>{freq}</changefreq>', f'    <priority>{prio}</priority>', '  </url>']
    lignes.append('</urlset>')
    open('sitemap.xml', 'w', encoding='utf-8').write('\n'.join(lignes) + '\n')

    print(f'{len(articles)} pages article, {len(videos)} pages vidéo, sitemap.xml refait.')


if __name__ == '__main__':
    main()
