#!/usr/bin/env python3
"""Builds the STAMP NEWS website (EN at /, ES at /es/) from one template so both languages stay identical in structure.
Usage: python3 build.py <output dir>"""
import html, os, sys

OUT = sys.argv[1]
# Public address used in canonical, hreflang and Open Graph tags. Phase 5 (domain connection):
#   python3 tools/build.py . https://stamp-news.com
SITE = (sys.argv[2] if len(sys.argv) > 2 else 'https://jlponscasasnovas-stampnews.github.io').rstrip('/')
CWS = 'https://chromewebstore.google.com/detail/stamp-news/kjmjkenahmhaeeikhajmlklepaojkhee'
FB = 'https://www.facebook.com/StampNewsOfficial'
PRIVACY = '/-stamp-news-privacy/'
ELPAIS = 'https://elpais.com/internacional/2026-10-17/la-rabia-de-los-estudiantes-los-agricultores-y-los-funcionarios-confluye-en-una-gran-protesta-en-toda-francia.html'
GV = 'https://globalvoices.org/2026/11/07/how-people-in-montenegro-are-making-their-country-cleaner/'
GV_TITLE = 'How people in Montenegro are making their country cleaner'
CCBY = 'https://creativecommons.org/licenses/by/3.0/'
VERSION = '2.3.2'
ZOOM_ICON = ('<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" '
             'stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/>'
             '<path d="M20 20l-4-4M11 8v6M8 11h6"/></svg>')

T = {
 'en': dict(
  path='/', other='/es/', legal='/legal/', cws=CWS + '?hl=en',
  title='STAMP NEWS — From links to knowledge | AI news archive for Chrome',
  desc='Stamp News is a free Chrome extension that turns the article you are reading into a Stamp: key points, sentiment, possible impact and your tags, saved in your own news archive.',
  og_alt='Stamp News: From links to knowledge.',
  skip='Skip to content', home='Stamp News home', nav_label='Main', menu='Menu', lang_label='Language',
  nav=[('#how', 'How it works'), ('#features', 'Features'), ('#video', 'Video'), ('#story', 'Our story'), ('#faq', 'FAQ'), ('#contact', 'Contact')],
  add='Add to Chrome', badge_alt='Available in the Chrome Web Store',
  kicker='Chrome extension · AI news archive',
  h1='From links to <em>knowledge.</em>',
  sub='Read smarter. Understand more. Save what matters.',
  body='Stamp News turns the article you are reading into a <strong>Stamp</strong>: key points, sentiment, possible impact and the tags you choose, saved with a screenshot in your own news archive.',
  note='Free · 20 AI analyses per month · For Chrome on computers',
  enlarge='Enlarge', enlarge_label='Enlarge: ',
  article_alt='Global Voices article “How people in Montenegro are making their country cleaner” open in Chrome',
  popup_alt='Stamp News analysis of a Global Voices article: key points, sentiment and category',
  hero_cap=f'Real screenshot of Stamp News {VERSION}. Article: “<a href="{GV}" rel="noopener">{GV_TITLE}</a>” by Daria Dergacheva, Global Voices, <a href="{CCBY}" rel="noopener license">CC BY 3.0</a>; images omitted and layout simplified. Not affiliated with Global Voices.',
  v_kicker='Official demo · 45 seconds', v_h2='Discover Stamp News',
  v_label='Stamp News demo video, 45 seconds, with English subtitles',
  v_fallback='Your browser cannot play this video.', v_download='Download the video (MP4)',
  v_note='English subtitles in the video. No autoplay, no cookies. Product demonstration using a previously generated AI analysis.',
  v_tr='Read the video text',
  v_lines=['Reading the news? Open a news article.', 'Click Stamp News.', 'Discover key points, sentiment and category with AI.',
           'Possible impact, key actors, tags and a suggested prediction.', 'Choose the tags you want to keep.',
           'Save it as a Stamp, with a screenshot of the page.', 'Your personal news archive in My Stamps.', 'Find and filter your Stamps by tag.',
           'Install Stamp News today.'],
  v_credit=f'Article shown: “How people in Montenegro are making their country cleaner”, Daria Dergacheva, <a href="{GV}" rel="noopener">Global Voices</a>, <a href="{CCBY}" rel="noopener license">CC BY 3.0</a>, reproduced with images omitted.',
  how_h2='How it works', how_lead='Three steps, in your own browser.',
  steps=[('Read', 'Open any news article in Chrome.'),
         ('Analyse', 'Click Stamp News. AI extracts the key points, sentiment, category, possible impact and key actors.'),
         ('Save', 'Choose your tags and save it as a Stamp, with a screenshot, in My Stamps.')],
  f_h2='Your personal news archive.', f_lead='Everything you stamp stays organised and easy to find.',
  feats=[('Key points with AI', 'Checked against the article text, with sentiment and category.'),
         ('Impact and key actors', 'Who is involved and what may change.'),
         ('Tags you choose', 'Keep the AI suggestions you want, then filter by tag.'),
         ('Your predictions', 'Write what you think will happen, with a probability.'),
         ('My Stamps', 'Search and filter every Stamp you have saved.'),
         ('Export', 'Download your archive as JSON or CSV.')],
  gallery_alt='My Stamps gallery filtered by the tag recycling', gallery_cap=f'My Stamps, filtered by #recycling. Real screenshot; the Stamp shows the Global Voices article cited above (<a href="{CCBY}" rel="noopener license">CC BY 3.0</a>).',
  t_h2='Transparent by design',
  cards=[('Stored in your browser.', 'Your Stamps are saved on your own device.'),
         ('Free plan.', '20 AI analyses per month.'),
         ('Honest about limits.', 'Long articles show a notice when only the first part is analysed.'),
         ('Text only.', 'It does not transcribe videos or podcasts.')],
  s_kicker='Our story', s_h2='From links to knowledge',
  s_p=['Stamp News was born from a simple concern. Every day we read news that sparks our interest, makes us think and helps us understand the world. Yet much of it ends up lost among hundreds of links.',
       'We wanted a tool to keep that news, analyse it, organise it and find it again over time.'],
  s_h3='Our first Stamp: La República de amarillo',
  s_p2='“La República de amarillo” was one of the first steps of this project, in October 2026, and the start of a new way of relating to information.',
  s_p3='It is not just about saving news, but about building our own archive of knowledge.',
  draft='Draft text, pending final approval by Josep.',
  s_link='Read the original story in El País',
  rep_alt='Our first Stamp: La República de amarillo, an AI-generated editorial illustration',
  rep_cap='AI-generated editorial illustration · Source story: El País, 17 Oct 2026',
  faq_h2='Frequently asked questions',
  faq=[('Is Stamp News free?', 'Yes. The free plan includes 20 AI analyses per month, subject to service availability.'),
       ('Where are my Stamps stored?', 'In your own browser. You can export them as JSON or CSV at any time.'),
       ('Which browsers are supported?', 'Google Chrome on computers, from the Chrome Web Store.'),
       ('Can I use it on my phone?', 'Not yet: Stamp News is a Chrome extension for computers.'),
       ('Does it work with videos and podcasts?', 'Stamp News analyses the text of the page. It does not transcribe audio or video.')],
  i_h2='Install Stamp News today.', i_p='From links to knowledge. Free, with 20 AI analyses per month.',
  c_h2='Contact', contacts=[('General', 'info@stamp-news.com'), ('Support', 'support@stamp-news.com'), ('Privacy', 'privacy@stamp-news.com')],
  footer_label='Footer', privacy='Privacy policy', legal_t='Legal notice',
  copy='© 2026 STAMP NEWS · Chrome is a trademark of Google LLC. · This website uses no cookies and no trackers.',
  version=f'Current version: {VERSION}', new_tab='',
 ),
 'es': dict(
  path='/es/', other='/', legal='/es/aviso-legal/', cws=CWS + '?hl=es',
  title='STAMP NEWS — De los enlaces al conocimiento | Archivo de noticias con IA para Chrome',
  desc='Stamp News es una extensión gratuita para Chrome que convierte el artículo que lees en un Stamp: ideas clave, tono, posible impacto y tus etiquetas, guardado en tu propio archivo de noticias.',
  og_alt='Stamp News: De los enlaces al conocimiento.',
  skip='Saltar al contenido', home='Inicio de Stamp News', nav_label='Principal', menu='Menú', lang_label='Idioma',
  nav=[('#how', 'Cómo funciona'), ('#features', 'Funciones'), ('#video', 'Vídeo'), ('#story', 'Nuestra historia'), ('#faq', 'Preguntas'), ('#contact', 'Contacto')],
  add='Añadir a Chrome', badge_alt='Disponible en Chrome Web Store',
  kicker='Extensión de Chrome · Archivo de noticias con IA',
  h1='De los enlaces al <em>conocimiento.</em>',
  sub='Lee mejor. Comprende más. Guarda lo que importa.',
  body='Stamp News convierte el artículo que estás leyendo en un <strong>Stamp</strong>: ideas clave, tono, posible impacto y las etiquetas que elijas, guardado con una captura en tu propio archivo de noticias.',
  note='Gratis · 20 análisis con IA al mes · Para Chrome en ordenador',
  enlarge='Ampliar', enlarge_label='Ampliar: ',
  article_alt='Artículo de Global Voices «How people in Montenegro are making their country cleaner» abierto en Chrome',
  popup_alt='Análisis de Stamp News de un artículo de Global Voices: ideas clave, tono y categoría',
  hero_cap=f'Captura real de Stamp News {VERSION} (la extensión está en inglés). Artículo: «<a href="{GV}" rel="noopener" hreflang="en">{GV_TITLE}</a>», de Daria Dergacheva, Global Voices, <a href="{CCBY}" rel="noopener license">CC BY 3.0</a>; sin imágenes y con el diseño simplificado. Sin relación con Global Voices.',
  v_kicker='Demostración oficial · 45 segundos', v_h2='Descubre Stamp News',
  v_label='Vídeo de demostración de Stamp News, 45 segundos, con subtítulos en castellano',
  v_fallback='Tu navegador no puede reproducir este vídeo.', v_download='Descargar el vídeo (MP4)',
  v_note='Subtítulos en castellano en el propio vídeo. Sin reproducción automática ni cookies. Demostración del producto con un análisis de IA generado previamente.',
  v_tr='Leer el texto del vídeo',
  v_lines=['¿Lees las noticias? Abre un artículo.', 'Pulsa Stamp News.', 'Descubre con IA las ideas clave, el tono y la categoría.',
           'Posible impacto, actores principales, etiquetas y una predicción sugerida.', 'Elige las etiquetas que quieres conservar.',
           'Guárdalo como Stamp, con una captura de la página.', 'Tu archivo personal de noticias, en My Stamps.', 'Busca y filtra tus Stamps por etiqueta.',
           'Instala Stamp News hoy.'],
  v_credit=f'Artículo mostrado: «How people in Montenegro are making their country cleaner», Daria Dergacheva, <a href="{GV}" rel="noopener" hreflang="en">Global Voices</a>, <a href="{CCBY}" rel="noopener license">CC BY 3.0</a>, reproducido sin imágenes.',
  how_h2='Cómo funciona', how_lead='Tres pasos, en tu propio navegador.',
  steps=[('Lee', 'Abre cualquier noticia en Chrome.'),
         ('Analiza', 'Pulsa Stamp News. La IA extrae las ideas clave, el tono, la categoría, el posible impacto y los actores principales.'),
         ('Guarda', 'Elige tus etiquetas y guárdala como Stamp, con una captura, en My Stamps.')],
  f_h2='Tu archivo personal de noticias.', f_lead='Todo lo que guardas queda ordenado y fácil de encontrar.',
  feats=[('Ideas clave con IA', 'Contrastadas con el texto del artículo, con tono y categoría.'),
         ('Impacto y actores principales', 'Quién interviene y qué puede cambiar.'),
         ('Etiquetas a tu medida', 'Quédate con las sugerencias de la IA que quieras y filtra por etiqueta.'),
         ('Tus predicciones', 'Escribe lo que crees que pasará, con una probabilidad.'),
         ('My Stamps', 'Busca y filtra todos los Stamps que hayas guardado.'),
         ('Exportar', 'Descarga tu archivo en JSON o CSV.')],
  gallery_alt='Galería My Stamps filtrada por la etiqueta recycling', gallery_cap=f'My Stamps, filtrado por #recycling. Captura real; el Stamp muestra el artículo de Global Voices citado arriba (<a href="{CCBY}" rel="noopener license">CC BY 3.0</a>).',
  t_h2='Transparente por diseño',
  cards=[('Guardado en tu navegador.', 'Tus Stamps se guardan en tu propio dispositivo.'),
         ('Plan gratuito.', '20 análisis con IA al mes.'),
         ('Claro con sus límites.', 'En los artículos largos se avisa cuando solo se analiza la primera parte.'),
         ('Solo texto.', 'No transcribe vídeos ni pódcast.')],
  s_kicker='Nuestra historia', s_h2='De los enlaces al conocimiento',
  s_p=['STAMP NEWS nace de una inquietud: cada día leemos noticias que despiertan nuestro interés, nos hacen reflexionar y nos ayudan a comprender el mundo. Sin embargo, muchas de ellas terminan perdiéndose entre cientos de enlaces.',
       'Quisimos crear una herramienta que permitiera conservar esas noticias, analizarlas, organizarlas y recuperarlas con el paso del tiempo.'],
  s_h3='Nuestro primer Stamp: La República de amarillo',
  s_p2='«La República de amarillo» representa uno de los primeros pasos de este proyecto, en octubre de 2026, y el inicio de una nueva forma de relacionarnos con la información.',
  s_p3='No se trata solamente de guardar noticias, sino de construir nuestro propio archivo de conocimiento.',
  draft='Texto en borrador, pendiente de la aprobación definitiva de Josep.',
  s_link='Leer la noticia original en El País',
  rep_alt='Nuestro primer Stamp: La República de amarillo, ilustración editorial generada con IA',
  rep_cap='Ilustración editorial generada con IA · Noticia original: El País, 17 oct. 2026',
  faq_h2='Preguntas frecuentes',
  faq=[('¿Stamp News es gratuito?', 'Sí. El plan gratuito incluye 20 análisis con IA al mes, sujetos a la disponibilidad del servicio.'),
       ('¿Dónde se guardan mis Stamps?', 'En tu propio navegador. Puedes exportarlos en JSON o CSV cuando quieras.'),
       ('¿Qué navegadores admite?', 'Google Chrome en ordenador, desde Chrome Web Store.'),
       ('¿Puedo usarlo en el móvil?', 'Todavía no: Stamp News es una extensión de Chrome para ordenador.'),
       ('¿Funciona con vídeos y pódcast?', 'Stamp News analiza el texto de la página. No transcribe audio ni vídeo.')],
  i_h2='Instala Stamp News hoy.', i_p='De los enlaces al conocimiento. Gratis, con 20 análisis con IA al mes.',
  c_h2='Contacto', contacts=[('General', 'info@stamp-news.com'), ('Soporte', 'support@stamp-news.com'), ('Privacidad', 'privacy@stamp-news.com')],
  footer_label='Pie de página', privacy='Política de privacidad', legal_t='Aviso legal',
  copy='© 2026 STAMP NEWS · Chrome es una marca de Google LLC. · Esta web no usa cookies ni rastreadores.',
  version=f'Versión actual: {VERSION}',
 ),
}


def head(L, t, path, title, desc, extra=''):
    other = 'es' if L == 'en' else 'en'
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}">
{extra}<meta name="theme-color" content="#D7262E">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/icon128.png">
<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/playfair-display-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<script src="/assets/js/site.js" defer></script>
</head>
<body>
'''


def header(L, t, on_home=True, lang_links=None):
    base = '' if on_home else t['path']
    nav = ''.join(f'<li><a href="{base}{h}">{n}</a></li>' for h, n in t['nav'])
    en_cur = ' aria-current="true"' if L == 'en' else ''
    es_cur = ' aria-current="true"' if L == 'es' else ''
    en_href, es_href = lang_links or (('/', '/es/') if on_home else ('/legal/', '/es/aviso-legal/'))
    return f'''<a class="skip" href="#main">{t['skip']}</a>
<header class="site-header">
<div class="wrap">
<a class="brand" href="{t['path']}" aria-label="{t['home']}"><img src="/assets/img/logo.webp" alt="" width="60" height="61"><span>STAMP NEWS</span></a>
<div class="nav">
<nav aria-label="{t['nav_label']}"><ul>{nav}</ul></nav>
<p class="lang" aria-label="{t['lang_label']}" style="margin:0"><a href="{en_href}" hreflang="en" lang="en"{en_cur}>EN</a><span class="sep" aria-hidden="true">|</span><a href="{es_href}" hreflang="es" lang="es"{es_cur}>ES</a></p>
<a class="btn btn-sm" href="{t['cws']}">{t['add']}</a>
<details class="menu">
<summary aria-label="{t['menu']}"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 6h18M3 12h18M3 18h18" stroke="#141414" stroke-width="2" stroke-linecap="round"/></svg></summary>
<div class="menu-panel"><nav aria-label="{t['menu']}"><ul>{nav}</ul></nav><a class="btn" href="{t['cws']}">{t['add']}</a></div>
</details>
</div>
</div>
</header>
'''


def footer(L, t):
    return f'''<footer class="site-footer">
<div class="wrap">
<div><p class="name">STAMP NEWS</p><p style="margin:0">{t['h1'].replace('<em>', '').replace('</em>', '')}</p></div>
<nav aria-label="{t['footer_label']}"><ul>
<li><a href="{PRIVACY}">{t['privacy']}</a></li>
<li><a href="{t['legal']}">{t['legal_t']}</a></li>
<li><a href="{t['cws']}">Chrome Web Store</a></li>
<li><a href="{FB}" rel="noopener">Facebook</a></li>
</ul></nav>
<p class="legal">{t['copy']} · {t['version']}</p>
</div>
</footer>
</body>
</html>
'''


def zoom(href, img_html, label):
    return f'<a class="zoom" href="{href}" aria-label="{label}">{img_html}<span class="zoom-label" aria-hidden="true">{ZOOM_ICON}{label.split(":")[0]}</span></a>'


def home(L):
    t = T[L]
    alt_links = (f'<link rel="alternate" hreflang="en" href="{SITE}/">\n<link rel="alternate" hreflang="es" href="{SITE}/es/">\n'
                 f'<link rel="alternate" hreflang="x-default" href="{SITE}/">\n'
                 f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="STAMP NEWS">\n'
                 f'<meta property="og:title" content="{t["title"].split(" | ")[0]}">\n<meta property="og:description" content="{html.escape(t["desc"])}">\n'
                 f'<meta property="og:url" content="{SITE}{t["path"]}">\n<meta property="og:image" content="{SITE}/assets/img/og-image-{L}.jpg">\n'
                 f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                 f'<meta property="og:image:alt" content="{t["og_alt"]}">\n<meta property="og:locale" content="{"en_GB" if L == "en" else "es_ES"}">\n'
                 f'<meta name="twitter:card" content="summary_large_image">\n')
    badge = f'<a class="badge" href="{t["cws"]}"><img src="/assets/img/chrome-web-store-badge.png" alt="{t["badge_alt"]}" width="192" height="58"></a>'
    steps = ''.join(f'<li><span class="num" aria-hidden="true">{i}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(t['steps'], 1))
    feats = ''.join(f'<li><strong>{a}</strong><span>{b}</span></li>' for a, b in t['feats'])
    cards = ''.join(f'<li><strong>{a}</strong> {b}</li>' for a, b in t['cards'])
    faq = ''.join(f'<dt>{q}</dt><dd>{a}</dd>' for q, a in t['faq'])
    lines = ''.join(f'<li>{x}</li>' for x in t['v_lines'])
    contacts = ''.join(f'<li><strong>{a}</strong><a href="mailto:{b}">{b}</a></li>' for a, b in t['contacts'])
    # Old Spanish site anchors (#que-hace, #sellos) keep working on the home page that old links point to.
    old_how = '<span id="que-hace"></span>' if L == 'en' else ''
    old_story = '<span id="sellos"></span>' if L == 'en' else ''
    popup = zoom('/assets/img/shot-analysis.webp', f'<img src="/assets/img/shot-analysis.webp" alt="{t["popup_alt"]}" width="280" height="544" fetchpriority="high">', t['enlarge_label'] + t['popup_alt'])
    gallery = zoom('/assets/img/shot-my-stamps.webp', f'<img src="/assets/img/shot-my-stamps.webp" alt="{t["gallery_alt"]}" width="1600" height="900" loading="lazy">', t['enlarge_label'] + t['gallery_alt'])
    rep = zoom('/assets/republica-amarillo.jpg', f'<img src="/assets/img/republica-amarillo.webp" alt="{t["rep_alt"]}" width="380" height="475" loading="lazy">', t['enlarge_label'] + t['rep_alt'])
    body = f'''<main id="main">
<section class="hero">
<div class="wrap">
<div class="hero-text">
<p class="kicker">{t['kicker']}</p>
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
<p class="body">{t['body']}</p>
<div class="cta-row"><a class="btn" href="{t['cws']}">{t['add']}</a>{badge}</div>
<p class="note">{t['note']}</p>
</div>
<div class="hero-media">
<img class="article" src="/assets/img/shot-article.webp" alt="{t['article_alt']}" width="1200" height="675">
<div class="popup">{popup}</div>
<p class="caption">{t['hero_cap']}</p>
</div>
</div>
</section>
<div class="redbar"></div>

<section class="section video" id="video" aria-labelledby="video-h">
<div class="wrap">
<p class="kicker">{t['v_kicker']}</p>
<h2 id="video-h">{t['v_h2']}</h2>
<video controls preload="none" playsinline poster="/assets/img/video-poster-{L}.webp" width="1280" height="720" aria-label="{t['v_label']}">
<source src="/assets/video/stampnews-demo-{L}.mp4" type="video/mp4">
<p>{t['v_fallback']} <a href="/assets/video/stampnews-demo-{L}.mp4">{t['v_download']}</a></p>
</video>
<p class="note">{t['v_note']}</p>
<details><summary>{t['v_tr']}</summary><ol>{lines}</ol><p style="margin-top:12px">{t['v_credit']}</p></details>
</div>
</section>

<section class="section" id="how" aria-labelledby="how-h">
<div class="wrap">{old_how}
<h2 id="how-h">{t['how_h2']}</h2>
<p class="lead">{t['how_lead']}</p>
<ol class="steps">{steps}</ol>
</div>
</section>

<section class="section features" id="features" aria-labelledby="features-h">
<div class="wrap">
<div class="features-text">
<h2 id="features-h">{t['f_h2']}</h2>
<p class="lead">{t['f_lead']}</p>
<ul class="feature-list">{feats}</ul>
</div>
<figure class="features-media" style="margin:0">{gallery}<figcaption class="caption">{t['gallery_cap']}</figcaption></figure>
</div>
</section>

<section class="section" aria-labelledby="transparency-h">
<div class="wrap">
<h2 id="transparency-h">{t['t_h2']}</h2>
<ul class="cards">{cards}</ul>
</div>
</section>

<section class="section story" id="story" aria-labelledby="story-h">
<div class="wrap">{old_story}
<figure>{rep}<figcaption class="caption">{t['rep_cap']}</figcaption></figure>
<div class="story-text">
<p class="kicker">{t['s_kicker']}</p>
<h2 id="story-h">{t['s_h2']}</h2>
<!-- DRAFT: philosophy text pending Josep's final approval. Remove the draft note below once approved. -->
<p>{t['s_p'][0]}</p>
<p>{t['s_p'][1]}</p>
<h3>{t['s_h3']}</h3>
<p>{t['s_p2']}</p>
<p>{t['s_p3']}</p>
<p class="draft-note">{t['draft']}</p>
<p><a href="{ELPAIS}" rel="noopener" hreflang="es" style="font-weight:600">{t['s_link']} →</a></p>
</div>
</div>
</section>

<section class="section faq" id="faq" aria-labelledby="faq-h">
<div class="wrap">
<h2 id="faq-h">{t['faq_h2']}</h2>
<dl>{faq}</dl>
</div>
</section>

<section class="install" aria-labelledby="install-h">
<div class="wrap">
<div><h2 id="install-h">{t['i_h2']}</h2><p>{t['i_p']}</p></div>
<div class="cta-row"><a class="btn btn-white" href="{t['cws']}">{t['add']}</a><a class="badge" href="{t['cws']}"><img src="/assets/img/chrome-web-store-badge.png" alt="{t['badge_alt']}" width="166" height="50" loading="lazy"></a></div>
</div>
</section>

<section class="section contact" id="contact" aria-labelledby="contact-h">
<div class="wrap">
<h2 id="contact-h">{t['c_h2']}</h2>
<ul>{contacts}<li><strong>Facebook</strong><a href="{FB}" rel="noopener">@StampNewsOfficial</a></li></ul>
</div>
</section>
</main>
'''
    return head(L, t, t['path'], t['title'], t['desc'], alt_links) + header(L, t) + body + footer(L, t)


LEGAL = {
 'en': ('Legal notice', 'This page identifies the owner of the STAMP NEWS website and extension.', [
   ('Owner', '<span class="pending">[Pending: name of the owner, tax ID (NIF) and postal address, provided by Josep]</span>'),
   ('Contact', '<a href="mailto:info@stamp-news.com">info@stamp-news.com</a> · Privacy: <a href="mailto:privacy@stamp-news.com">privacy@stamp-news.com</a>'),
   ('Purpose', 'Information about the Stamp News extension for Google Chrome and a link to install it from the Chrome Web Store.'),
   ('Privacy', f'How the extension handles data is explained in the <a href="{PRIVACY}">privacy policy</a>. This website uses no cookies and no trackers.'),
   ('Intellectual property', 'The STAMP NEWS name, logo and texts belong to their owner. Screenshots show third-party articles under their own licences, credited where they appear. Chrome and the Chrome Web Store badge are trademarks of Google LLC.')]),
 'es': ('Aviso legal', 'Esta página identifica al titular de la web y de la extensión STAMP NEWS.', [
   ('Titular', '<span class="pending">[Pendiente: nombre del titular, NIF y domicilio, que facilitará Josep]</span>'),
   ('Contacto', '<a href="mailto:info@stamp-news.com">info@stamp-news.com</a> · Privacidad: <a href="mailto:privacy@stamp-news.com">privacy@stamp-news.com</a>'),
   ('Finalidad', 'Información sobre la extensión Stamp News para Google Chrome y enlace para instalarla desde Chrome Web Store.'),
   ('Privacidad', f'El tratamiento de datos de la extensión se explica en la <a href="{PRIVACY}">política de privacidad</a>. Esta web no usa cookies ni rastreadores.'),
   ('Propiedad intelectual', 'El nombre, el logotipo y los textos de STAMP NEWS pertenecen a su titular. Las capturas muestran artículos de terceros con sus propias licencias, citadas donde aparecen. Chrome y el distintivo de Chrome Web Store son marcas de Google LLC.')]),
}


def legal(L):
    t = T[L]
    h1, lead, parts = LEGAL[L]
    alt = (f'<link rel="alternate" hreflang="en" href="{SITE}/legal/">\n<link rel="alternate" hreflang="es" href="{SITE}/es/aviso-legal/">\n'
           '<meta name="robots" content="noindex">\n')
    body = f'<main id="main" class="page"><h1>{h1}</h1><p>{lead}</p>' + ''.join(f'<h2>{a}</h2><p>{b}</p>' for a, b in parts) + '</main>\n'
    return head(L, t, t['legal'], f'{h1} — STAMP NEWS', lead, alt) + header(L, t, on_home=False) + body + footer(L, t)


def notfound():
    t = T['en']
    body = ('<main id="main" class="page"><h1>Page not found</h1><p>This page does not exist. <a href="/">Go to the Stamp News home page</a>.</p>'
            '<h2 lang="es">Página no encontrada</h2><p lang="es">Esta página no existe. <a href="/es/">Ir a la portada de Stamp News</a>.</p></main>\n')
    return head('en', t, '/404.html', 'Page not found — STAMP NEWS', 'Page not found.', '<meta name="robots" content="noindex">\n') + header('en', t, on_home=False, lang_links=('/', '/es/')) + body + footer('en', t)


def write(rel, text):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(text)


write('index.html', home('en'))
write('es/index.html', home('es'))
write('legal/index.html', legal('en'))
write('es/aviso-legal/index.html', legal('es'))
write('404.html', notfound())
print('built', OUT)
