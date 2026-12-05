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
import functools
import glob
import html
import http.server
import json
import os
import re
import subprocess
import tempfile
import threading
from urllib.parse import quote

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


CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def conteneur(ident):
    """Bloc « chargement » laissé vide dans le modèle (article.html / video.html), rempli ensuite par le JavaScript."""
    return f'<div id="{ident}">\n      <div class="loading loading--page"><div class="loading__spinner"></div></div>\n    </div>'


def prerendre(noms, ident='article-single', marqueur='prose'):
    """Texte complet des articles écrit dans le HTML (SEO) : Google et les aperçus le lisent sans JavaScript.
    Chrome invisible ouvre chaque page sur un petit serveur local et on recopie le contenu affiché.
    Le JavaScript de la page le réaffiche ensuite à l'identique."""
    if not os.path.exists(CHROME):
        print('Chrome introuvable : articles non pré-rendus (le site marche quand même).')
        return {}
    class Silencieux(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    gestion = functools.partial(Silencieux, directory=RACINE)
    serveur = http.server.ThreadingHTTPServer(('127.0.0.1', 0), gestion)
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    rendus = {}
    try:
        for nom in noms:
            # Chrome 158 écrit parfois la page puis reste bloqué à la fermeture : on garde ce qu'il a écrit
            with tempfile.TemporaryFile('w+', encoding='utf-8', errors='replace') as sortie:
                try:
                    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--virtual-time-budget=10000', '--dump-dom',
                                    f'http://127.0.0.1:{serveur.server_port}/{nom}'],
                                   stdout=sortie, stderr=subprocess.DEVNULL, timeout=60)
                except subprocess.TimeoutExpired:
                    pass
                sortie.seek(0)
                dom = sortie.read()
            m = re.search(rf'<div id="{ident}">(.*?)</div>\s*</main>', dom, re.S)
            if not m or marqueur not in m.group(1):
                print('pré-rendu impossible :', nom)
                continue
            contenu = re.sub(r'\s(?:style|data-rv)="[^"]*"', '', m.group(1))   # états d'animation du navigateur
            # Le lecteur YouTube n'est ajouté que par le JavaScript : sinon il se chargerait deux fois
            contenu = re.sub(r'<iframe\b.*?</iframe>', '', contenu, flags=re.S)
            contenu = re.sub(r'\sclass="([^"]*)\bis-active\b', r' class="\1', contenu)
            # Les boutons de partage ont été écrits avec l'adresse du serveur local : remettre celle du site
            local = f'http://127.0.0.1:{serveur.server_port}/'
            contenu = contenu.replace(quote(local, safe=''), quote(SITE, safe='')).replace(local, SITE)
            rendus[nom] = contenu
    finally:
        serveur.shutdown()
    return rendus


AUTEUR = {'@type': 'Person', '@id': SITE + '#personne', 'name': 'Exaucé Mazunda', 'url': SITE}


def fil_ariane(rubrique, rubrique_url, titre, url):
    """Fil d'Ariane (BreadcrumbList) : le même que celui affiché en haut de la page."""
    etapes = [('Accueil', SITE), (rubrique, SITE + rubrique_url), (titre, url)]
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(etapes, 1)]}


def graphe(*noeuds):
    """Plusieurs types schema.org dans un seul bloc JSON-LD."""
    return {'@context': 'https://schema.org', '@graph': [{k: v for k, v in n.items() if k != '@context'} for n in noeuds]}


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
        page = remplacer_meta(modele_a, a['title'], court(a['excerpt'], 158), SITE + nom,
                              image, 1200 if image else None, 630 if image else None,
                              graphe(schema_article(a, SITE + nom, image),
                                     fil_ariane('Articles', 'articles.html', a['title'], SITE + nom)))
        open(nom, 'w', encoding='utf-8').write(page)
        pages.append((nom, a.get('date', ''), 'monthly', '0.7'))

    for v in videos:
        nom = f"video-{v['slug']}.html"
        image = v.get('thumbnail') or None
        page = remplacer_meta(modele_v, v['title'], court(v.get('description', ''), 158), SITE + nom,
                              image, 1280 if image else None, 720 if image else None,
                              graphe(schema_video(v, SITE + nom),
                                     fil_ariane('Formations vidéo', 'videos.html', v['title'], SITE + nom)))
        open(nom, 'w', encoding='utf-8').write(page)
        pages.append((nom, v.get('date', ''), 'monthly', '0.6'))

    fixes = [('', 'weekly', '1.0'), ('about.html', 'monthly', '0.8'), ('articles.html', 'weekly', '0.9'),
             ('videos.html', 'weekly', '0.9'), ('resources.html', 'weekly', '0.9'),
             ('services.html', 'monthly', '0.8'), ('contact.html', 'monthly', '0.7'),
             ('confidentialite.html', 'yearly', '0.3')]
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

    # Texte des articles et des vidéos écrit dans le HTML (pages déjà créées ci-dessus) :
    # Google et les aperçus le lisent sans exécuter le JavaScript
    lots = [([f"article-{a['slug']}.html" for a in articles], 'article-single', 'prose'),
            ([f"video-{v['slug']}.html" for v in videos], 'video-single', '<h1')]
    for noms, ident, marqueur in lots:
        for nom, contenu in prerendre(noms, ident, marqueur).items():
            page = open(nom, encoding='utf-8').read()
            if conteneur(ident) in page:
                page = page.replace(conteneur(ident), f'<div id="{ident}">{contenu}</div>', 1)
                open(nom, 'w', encoding='utf-8').write(page)
                print('texte écrit dans', nom)

    print(f'{len(articles)} pages article, {len(videos)} pages vidéo, sitemap.xml refait.')


if __name__ == '__main__':
    main()
