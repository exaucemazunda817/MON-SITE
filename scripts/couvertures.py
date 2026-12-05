#!/usr/bin/env python3
"""Crée l'image de couverture (1200×630) de chaque article, aux couleurs de la charte.

C'est l'image que WhatsApp et Facebook affichent quand on partage un article.
Elle est dessinée en HTML (polices Bodoni Moda et Hanken Grotesk, monogramme,
arche), puis photographiée par Google Chrome en mode invisible.

    python3 scripts/couvertures.py            # crée les couvertures manquantes
    python3 scripts/couvertures.py --refaire  # refait toutes les couvertures

Si une illustration existe dans scripts/images-couvertures/<slug>.jpg, elle sert de fond
(dégradé sombre à gauche, titre, nom de l'auteur). Sinon : couverture graphique (arche).

Les images sont rangées dans assets/images/couvertures/<slug>.jpg.
Relancer ensuite : python3 scripts/pages-partage.py (il met la couverture dans l'aperçu)
"""
import html
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSSIER = os.path.join(RACINE, 'assets', 'images', 'couvertures')
ILLUSTRATIONS = os.path.join(RACINE, 'scripts', 'images-couvertures')  # non publié (.vercelignore)
AUTEUR = 'Exaucé Mazunda'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
POLICES = ('https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;'
           '0,6..96,500;1,6..96,400&family=Hanken+Grotesk:wght@400;500;600&display=block')


def titre_html(titre):
    """Met la fin du titre (environ 60 % des mots) en italique safran, sur sa propre ligne,
    comme les titres du site."""
    mots = titre.split()
    coupe = max(1, int(len(mots) * 0.4))
    debut, fin = ' '.join(mots[:coupe]), ' '.join(mots[coupe:])
    return f'{html.escape(debut)} <em>{html.escape(fin)}</em>' if fin else html.escape(debut)


def taille_titre(titre):
    n = len(titre)
    return 74 if n <= 45 else 62 if n <= 70 else 52


def illustration(article):
    """Illustration de fond propre à l'article, si elle existe (dossier non publié)."""
    chemin = os.path.join(ILLUSTRATIONS, article['slug'] + '.jpg')
    return chemin if os.path.exists(chemin) else None


def page_illustree(article, image):
    """Couverture avec illustration en fond : dégradé sombre à gauche, titre et nom de l'auteur."""
    brand = 'file://' + os.path.join(RACINE, 'assets', 'brand')
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="{POLICES}">
<style>
  :root {{ --indigo: #2A2FBF; --safran: #F5B731; --lin: #F4EFE6; --nuit: #14163F; --on-dark: #DCD8EC; }}
  * {{ box-sizing: border-box; margin: 0; }}
  html, body {{ width: 1200px; height: 630px; overflow: hidden; }}
  body {{
    position: relative; color: var(--lin); background: var(--nuit);
    font-family: 'Hanken Grotesk', Arial, sans-serif; -webkit-font-smoothing: antialiased;
  }}
  .fond {{ position: absolute; inset: 0; width: 1200px; height: 630px; object-fit: cover; object-position: 50% 40%; }}
  .voile {{ position: absolute; inset: 0;
           background: linear-gradient(90deg, rgba(20, 22, 63, .94) 0%, rgba(20, 22, 63, .86) 30%,
                       rgba(20, 22, 63, .45) 50%, rgba(20, 22, 63, 0) 64%),
                       linear-gradient(0deg, rgba(20, 22, 63, .55) 0%, rgba(20, 22, 63, 0) 30%); }}
  .txt {{ position: absolute; left: 64px; top: 64px; width: 600px; display: flex; flex-direction: column; gap: 22px; }}
  .kick {{ font-size: 16px; font-weight: 600; letter-spacing: .24em; text-transform: uppercase; color: var(--safran);
          display: flex; align-items: center; gap: 14px; }}
  .kick::before {{ content: ''; width: 40px; height: 2px; background: var(--safran); border-radius: 2px; }}
  h1 {{ font-family: 'Bodoni Moda', Georgia, serif; font-weight: 500; font-size: 58px;
       line-height: 1.05; letter-spacing: -.015em; text-wrap: balance; }}
  h1 em {{ display: block; font-style: italic; font-weight: 400; color: var(--safran); }}
  .auteur {{ display: flex; flex-direction: column; gap: 6px; padding-top: 18px;
            border-top: 1px solid rgba(244, 239, 230, .28); width: 540px; }}
  .auteur strong {{ font-family: 'Bodoni Moda', Georgia, serif; font-weight: 500; font-size: 32px; letter-spacing: .01em; }}
  .auteur span {{ font-size: 15px; letter-spacing: .08em; text-transform: uppercase; color: var(--on-dark); }}
  .pied {{ position: absolute; left: 64px; bottom: 48px; display: flex; align-items: center; gap: 24px; }}
  .pied img {{ height: 50px; }}
  .pied span {{ font-size: 17px; color: var(--on-dark); letter-spacing: .04em; padding-left: 24px;
               border-left: 1px solid rgba(244, 239, 230, .3); }}
</style></head>
<body>
  <img class="fond" src="file://{image}" alt="">
  <div class="voile"></div>
  <div class="txt">
    <span class="kick">{html.escape(article.get('category', 'Article'))}</span>
    <h1>{titre_html(article['title'])}</h1>
    <div class="auteur"><strong>{html.escape(AUTEUR)}</strong><span>Juriste · Formateur · Entrepreneur · Écrivain</span></div>
  </div>
  <div class="pied">
    <img src="{brand}/logo-horizontal-fonce.svg" alt="">
    <span>monsieurmazunda.site</span>
  </div>
</body></html>"""


def page(article):
    image = illustration(article)
    if image:
        return page_illustree(article, image)
    brand = 'file://' + os.path.join(RACINE, 'assets', 'brand')
    lecture = f"{article['readTime']} min de lecture" if article.get('readTime') else 'Article'
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="{POLICES}">
<style>
  :root {{ --indigo: #2A2FBF; --safran: #F5B731; --lin: #F4EFE6; --nuit: #14163F; --on-dark: #DCD8EC; }}
  * {{ box-sizing: border-box; margin: 0; }}
  html, body {{ width: 1200px; height: 630px; overflow: hidden; }}
  body {{
    position: relative; background-color: var(--nuit); color: var(--lin);
    background-image: repeating-linear-gradient(180deg, rgba(244, 239, 230, .04) 0 2px, transparent 2px 20px);
    font-family: 'Hanken Grotesk', Arial, sans-serif; -webkit-font-smoothing: antialiased;
  }}
  .txt {{ position: absolute; left: 72px; top: 76px; width: 640px; display: flex; flex-direction: column; gap: 26px; }}
  .kick {{ font-size: 17px; font-weight: 600; letter-spacing: .24em; text-transform: uppercase; color: var(--safran);
          display: flex; align-items: center; gap: 14px; }}
  .kick::before {{ content: ''; width: 40px; height: 2px; background: var(--safran); border-radius: 2px; }}
  h1 {{ font-family: 'Bodoni Moda', Georgia, serif; font-weight: 500; font-size: {taille_titre(article['title'])}px;
       line-height: 1.04; letter-spacing: -.015em; }}
  h1 em {{ display: block; font-style: italic; font-weight: 400; color: var(--safran); }}
  h1 {{ text-wrap: balance; }}
  .meta {{ font-size: 20px; color: var(--on-dark); }}
  .pied {{ position: absolute; left: 72px; bottom: 56px; display: flex; align-items: center; gap: 28px; }}
  .pied img {{ height: 62px; }}
  .pied span {{ font-size: 18px; color: var(--on-dark); letter-spacing: .04em; padding-left: 28px;
               border-left: 1px solid rgba(244, 239, 230, .25); }}
  .arche {{ position: absolute; right: 88px; top: 70px; width: 300px; height: 490px; }}
  .arche__ring {{ position: absolute; inset: -16px -16px 16px 16px; border: 1.5px solid var(--safran);
                 border-radius: 999px 999px 16px 16px; }}
  .arche__fond {{ position: absolute; inset: 0; border-radius: 999px 999px 16px 16px; overflow: hidden;
                 background-color: var(--indigo);
                 background-image: repeating-linear-gradient(180deg, rgba(244, 239, 230, .06) 0 2px, transparent 2px 20px);
                 display: flex; align-items: flex-end; justify-content: center; padding-bottom: 64px; }}
  .arche__fond img {{ width: 190px; }}
</style></head>
<body>
  <div class="txt">
    <span class="kick">{html.escape(article.get('category', 'Article'))}</span>
    <h1>{titre_html(article['title'])}</h1>
    <span class="meta">{html.escape(lecture)}</span>
  </div>
  <div class="pied">
    <img src="{brand}/logo-horizontal-fonce.svg" alt="">
    <span>monsieurmazunda.site</span>
  </div>
  <div class="arche"><div class="arche__ring"></div><div class="arche__fond">
    <img src="{brand}/monogramme-fonce.svg" alt="">
  </div></div>
</body></html>"""


def photographier(article, sortie):
    with tempfile.TemporaryDirectory() as tmp:
        source, png = os.path.join(tmp, 'couverture.html'), os.path.join(tmp, 'couverture.png')
        open(source, 'w', encoding='utf-8').write(page(article))
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        '--force-device-scale-factor=1', '--window-size=1200,630',
                        '--allow-file-access-from-files', '--virtual-time-budget=8000',
                        f'--screenshot={png}', 'file://' + source],
                       capture_output=True, timeout=90)
        # Chrome 158 écrit parfois l'image puis sort en erreur à la fermeture : seule l'image compte
        if not os.path.exists(png):
            sys.exit('Chrome n’a pas produit l’image de couverture.')
        im = Image.open(png).convert('RGB')
        if im.size != (1200, 630):
            im = im.crop((0, 0, 1200, 630))
        im.save(sortie, 'JPEG', quality=86, optimize=True, progressive=True)


def main():
    if not os.path.exists(CHROME):
        sys.exit('Google Chrome est introuvable : impossible de créer les couvertures.')
    refaire = '--refaire' in sys.argv
    os.makedirs(DOSSIER, exist_ok=True)
    articles = json.load(open(os.path.join(RACINE, 'content', 'articles.json'), encoding='utf-8'))
    for a in articles:
        sortie = os.path.join(DOSSIER, a['slug'] + '.jpg')
        if os.path.exists(sortie) and not refaire:
            print('déjà là :', a['slug'])
            continue
        photographier(a, sortie)
        print('créée    :', os.path.relpath(sortie, RACINE))


if __name__ == '__main__':
    main()
