"""Build the educational publication. Reuse the approved documentary and shared records."""
import argparse
import json
from html import escape as e
from pathlib import Path
import os
import re
from documentary import build_documentary
from journal import build as build_journal
from evidence import research, action, classroom

ROOT = Path(__file__).resolve().parent
DIST = Path(os.environ.get('RIVER_OUTPUT_DIR', ROOT / 'dist')).resolve()
PHOTOS = json.loads((ROOT / 'content/photos.json').read_text())
EMAIL = json.loads((ROOT / 'content/contact.json').read_text())['email']
TITLE = 'When the River Is the Only Choice'
ORIGIN = ''
REVIEW = True
PAGES = [('','Home'),('documentary','Documentary'),('research','Research'),('photo-journal','Photo Journal'),('about','About'),('contact','Contact'),('take-action','Take Action')]
MARK = '<span class="river-mark" aria-hidden="true"><i></i><i></i><i></i></span>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/></svg>'
BOOK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M3 5c4-1 7 0 9 2 2-2 5-3 9-2v13c-4-1-7 0-9 2-2-2-5-3-9-2zM12 7v13"/></svg>'

def nav(prefix, active):
    links = []
    navigation = [('documentary','Documentary'), ('photo-journal','Photo Journal'), ('research','Research'),
                  ('map','Interactive Map'), ('field-guide','Field Guide'), ('take-action','Take Action'),
                  ('about','About'), ('contact','Contact')]
    for slug, label in navigation if os.environ.get('RIVER_ASTRO') else PAGES:
        href = prefix + (slug+'/' if slug else '') + 'index.html'
        attrs = ' aria-current="page"' if active == slug else ''
        if slug == 'take-action':
            attrs += ' class="site-action"'
        links.append(f'<a href="{href}"{attrs}>{label}</a>')
    return f'''<a class="site-skip" href="#main">Skip to content</a><header class="site-header"><a class="site-brand" href="{prefix}index.html">{MARK}When the River</a><button type="button" class="site-menu" aria-controls="site-links" aria-expanded="false">Menu</button><nav class="site-links" id="site-links" aria-label="Main navigation">{''.join(links)}</nav></header>'''

def footer(prefix):
    return f'''<footer class="site-footer"><div><a class="site-brand" href="{prefix}index.html">When the River Is the Only Choice</a><small>Independent publication by Ifeoluwa Ajibade</small></div><div class="foot-links"><a href="{prefix}documentary/index.html#credits">Photo credits</a><a href="{prefix}about/index.html#privacy">Privacy</a><a href="{prefix}contact/index.html">Contact the editor</a></div></footer>'''

def page(path, active, title, desc, body, styles=(), scripts=(), image='orle'):
    prefix = '../' * len(Path(path).parent.parts)
    css = ''.join(f'<link rel="stylesheet" href="{prefix}{s}">' for s in styles)
    js = ''.join(f'<script defer src="{prefix}{s}"></script>' for s in scripts)
    route = '/' + path.removesuffix('index.html')
    sharing = metadata(route, image, title, desc)
    document = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#173a30"><title>{e(title)}</title><meta name="author" content="Ifeoluwa Ajibade"><meta name="description" content="{e(desc,quote=True)}"><meta property="og:title" content="{e(title,quote=True)}"><meta property="og:type" content="website"><meta property="og:description" content="{e(desc,quote=True)}">{sharing}<link rel="icon" href="{prefix}favicon.png" type="image/png"><link rel="stylesheet" href="{prefix}assets/site.css">{css}<script defer src="{prefix}assets/site.js"></script>{js}</head><body>{nav(prefix,active)}<main id="main" tabindex="-1">{body}</main>{footer(prefix)}</body></html>'''
    if os.environ.get('RIVER_ASTRO'):
        document = document.replace('</head>', f'<link rel="stylesheet" href="{prefix}assets/editorial-3866994.css"></head>')
        document = document.replace('<body>', f'<body class="river-edition edition-{active or "home"}">')
    write(path,document)

def metadata(path, image, title=None, desc=None):
    if REVIEW:
        return '<meta name="robots" content="noindex,nofollow">'
    url = e(ORIGIN + path, quote=True)
    asset = e(ORIGIN + '/images/' + image + '.webp', quote=True)
    alt = e(PHOTOS[image]['alt'], quote=True)
    schema = ''
    if title and path.startswith('/photos/'):
        photo = PHOTOS[image]
        graph = [
            {'@type': 'Photograph', 'name': photo['title'], 'caption': photo['context'],
             'creator': {'@type': 'Person', 'name': photo['author']},
             'contentUrl': ORIGIN + '/images/' + photo['file'], 'license': photo['licenseUrl'],
             'url': ORIGIN + path, 'isBasedOn': photo['source']},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': ORIGIN+'/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Photo Journal', 'item': ORIGIN+'/photo-journal/'},
                {'@type': 'ListItem', 'position': 3, 'name': photo['title'], 'item': ORIGIN+path},
            ]},
        ]
        schema = json.dumps({'@context': 'https://schema.org', '@graph': graph})
    elif title and path == '/documentary/':
        schema = json.dumps({'@context': 'https://schema.org', '@type': 'Article', 'headline': title,
                             'description': desc, 'url': ORIGIN+path, 'image': ORIGIN+'/images/'+PHOTOS[image]['file'],
                             'author': {'@type': 'Person', 'name': 'Ifeoluwa Ajibade'}})
    verification = ''.join(
        f'<meta name="{name}" content="{e(value, quote=True)}">'
        for name, variable in [('google-site-verification', 'GOOGLE_SITE_VERIFICATION'),
                               ('msvalidate.01', 'BING_SITE_VERIFICATION')]
        if (value := os.environ.get(variable))
    ) if path == '/' else ''
    structured = '<script type="application/ld+json">' + schema.replace('<', '\\u003c') + '</script>' if schema else ''
    return (f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{asset}"><meta property="og:image:alt" content="{alt}">'
            '<meta name="twitter:card" content="summary_large_image">' + structured + verification)


def write(path,document):
    target = DIST/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(document,encoding='utf-8')

def home():
    chapters=['The Empty Bucket','The Cost of a Choice','The Borehole That Stopped Working','Who Gets a Say?','Beyond the First Drop']
    cards=[]
    for i,label in enumerate(chapters,1):
        cards.append(f'<a class="chapter-tile" href="documentary/index.html#chapter-{i}"><span class="tile-body"><span class="tile-label">Chapter {i:02d}</span><strong>{label}</strong></span></a>')
    return f'''<section class="home-hero" id="photo-orle" aria-labelledby="publication-title"><img src="images/orle.webp" width="1450" height="816" alt="{e(PHOTOS['orle']['alt'],quote=True)}" fetchpriority="high"><div class="home-inner hero-copy"><p class="home-kicker rule">A photographic documentary</p><h1 id="publication-title"><span>When the River</span><span>Is the <em>Only Choice</em></span></h1><p class="hero-dek">When the nearest water is unsafe and the safer source is too far, too costly, or broken, what choices are left?</p><div class="hero-links"><a class="home-cta" href="documentary/index.html">{BOOK}Begin with Amina</a><a class="hero-more" href="photo-journal/index.html#map">Explore the map</a></div></div><div class="home-inner hero-caption"><span class="place-label">{PIN}River Orle · Osihomole village, Edo State · Regional photograph</span><a href="photos/orle/index.html">Photograph by Chisco9ogie · CC BY-SA 4.0</a></div></section>
    <section class="home-thesis home-inner" aria-labelledby="thesis-title">
    <div><p class="home-kicker">The question behind the story</p><h2 class="section-title" id="thesis-title">A source can exist and still be out of reach.</h2></div>
    <div><p>In Tinda, researchers described packaged borehole water that many residents could not afford. In the Niger Delta, an inventory found that only 89 of 374 surveyed facilities were working when researchers checked.</p>
    <p>Both cases ask the same question. What would make safer water a dependable option tomorrow morning?</p>
    <a class="underlink" href="research/index.html#access">Compare the evidence</a></div></section>
    <section class="home-section home-inner" aria-labelledby="chapters-title"><p class="home-kicker">The documentary</p><div class="eyeline"><h2 id="chapters-title" class="section-title">Five chapters with Amina</h2><a href="documentary/index.html#chapters">View the chapter timeline</a></div><div class="chapter-strip">{''.join(cards)}</div><p class="home-note">Amina and Àlàáfíà Village are fictional. Her story draws on published research from rural Nigeria. The photographs show real people and places. <a href="documentary/index.html#credits">Photographs and credits</a></p></section>
    <section class="geofeature"><div class="home-inner split-feature"><div><p class="home-kicker">Photo Journal</p><h2 class="section-title">Where the research takes place</h2><p>In Tinda, researchers photographed the community’s water sources. In the Niger Delta, a facility survey recorded which water points were working when researchers visited. Explore each place and the evidence behind its story.</p><a class="underlink" href="photo-journal/index.html">Browse the Photo Journal</a><a class="underlink" href="research/index.html">Read the evidence</a></div><figure id="photo-agbere"><img src="images/agbere.webp" alt="{e(PHOTOS['agbere']['alt'],quote=True)}" width="885" height="1180" loading="lazy"><figcaption class="figcredit">Agbere waterside, Bayelsa State. Regional context. <a href="photos/agbere/index.html">Kenogenic · CC BY-SA 4.0</a></figcaption></figure></div></section>'''

def about():
    return '''<header class="page-width editorial-intro"><p class="kicker">About the Project</p><h1>Behind the documentary</h1><p class="intro">When a household understands the risk of river water, what other choices can it actually reach, afford, and depend on?</p></header><div class="page-width about-grid about-text"><div class="editorial-copy"><section><h2>From research to a story</h2><p>Ifeoluwa Ajibade began this project while studying at Towson University. The independent publication asks why a household might continue using a river after learning that its water could be unsafe. It grew out of a research essay that examined what makes safer water reachable, affordable, and dependable.</p></section><section><h2>Fiction and field evidence</h2><p>The evidence comes from published field studies, research reviews, and attributed reporting. Amina, her family, Mama Sade, and Àlàáfíà Village are fictional. The residents and landscapes in the photographs belong to real places. Each research entry gives the location, date, and limits of its findings. Amina’s village has no marker on the research map.</p><p><a href="../research/index.html">Explore the published evidence</a></p></section><section><h2>Photographs and corrections</h2><p>The Photo Journal records who made each image, where the source places it, its reuse terms, and any changes to the file. A regionally relevant image carries its own location. If you recognize a place or spot an error, send the entry link and your source to the editor.</p><p><a href="../documentary/index.html#credits">Read all photographic credits</a> · <a href="../contact/index.html">Suggest a correction</a></p></section><section id="privacy"><h2>Reader privacy</h2><p>You can read, filter photographs, and explore the local research map without an account. The publication uses no analytics or response collection. Opening an optional online map background sends ordinary connection information to the tile provider. External resources have their own privacy policies.</p><p>The contact form prepares a draft on your device. You decide whether to send it through your email app. The research pages cite published sources. Coursework survey data stays private.</p></section></div></div>'''

def contact():
    address=e(EMAIL,quote=True)
    return f'''<header class="page-width editorial-intro"><p class="kicker">Contact</p><h1>Write to the editor</h1><p class="intro">Have a correction, a question about a study, or an update to a photograph’s credit? Include the page you were reading so I can find it.</p></header><div class="page-width contact-grid"><form id="editor-note" class="note-form" data-email="{address}" action="mailto:{address}" method="post" enctype="text/plain"><h2>Prepare an email</h2><label for="topic">What is your note about?</label><select id="topic" name="topic"><option>Research or location correction</option><option>Photograph credit or rights</option><option>Classroom or campus discussion</option><option>General inquiry</option></select><label for="page">Page or entry link (optional)</label><input id="page" name="page" maxlength="650"><label for="message">Your message</label><textarea id="message" name="message" rows="5" required maxlength="6000"></textarea><div class="note-actions"><button type="submit" value="email">Open email draft</button><button type="submit" value="download">Save a text copy</button></div><p class="note-status" role="status"></p></form><aside><p class="kicker">Project editor</p><h2>Ifeoluwa Ajibade</h2><p><a href="mailto:{address}">{address}</a></p><p>The form opens your email app with your note ready to review. You can also write directly using the address above.</p><p>For photograph inquiries, include the image title and the creator’s name. For a research correction, include the study or source you would like me to check.</p></aside></div>'''

def main():
    global REVIEW, ORIGIN
    cli = argparse.ArgumentParser(description="Build the independent publication")
    cli.add_argument('--public-origin', help='Confirmed HTTPS origin, used only after release approval')
    args = cli.parse_args()
    if args.public_origin:
        if not re.fullmatch(r'https://[A-Za-z0-9.-]+', args.public_origin):
            cli.error('--public-origin must be a bare HTTPS origin')
        ORIGIN = args.public_origin
        REVIEW = False
    page('index.html','',TITLE,'A photographic documentary, research archive and interactive map exploring water access in rural Nigerian communities.',home())
    page('about/index.html','about','About the Project · '+TITLE,'The author, methods, photo ethics and privacy practices behind the research documentary.',about())
    page('contact/index.html','contact','Contact · '+TITLE,'Write to Ifeoluwa Ajibade with corrections, research questions and photo rights inquiries.',contact(),scripts=['assets/contact.js'])
    documentary = build_documentary(nav('../','documentary'),footer('../'),metadata('/documentary/', 'river', 'The Documentary · '+TITLE, 'Five chapters on water access in rural Nigeria.'))
    write('documentary/index.html',documentary)
    page('research/index.html','research','Research & Evidence · '+TITLE,'Explore published findings on household water access, water quality and infrastructure in rural Nigeria.',research(),styles=['evidence-assets/sections.css'])
    page('take-action/index.html','take-action','Beyond Awareness · '+TITLE,'Explore WaterAid advocacy, fundraising and student-led conversations at Towson.',action(),styles=['evidence-assets/sections.css'])
    placements = {
        'orle': '../../index.html#photo-orle',
        'agbere': '../../index.html#photo-agbere',
        'tinda1': '../../research/index.html#photo-tinda1',
        'commission': '../../take-action/index.html#photo-commission',
    }
    if os.environ.get('RIVER_ASTRO'):
        placements.pop('orle')
        placements.pop('agbere')
    placements.update({
        key: f'../../documentary/index.html#photo-{key}'
        for key in re.findall(r'id="photo-([A-Za-z0-9]+)"',documentary)
    })
    journal,entries=build_journal(PHOTOS, placements)
    journal=journal.replace('<!--MAP-->',(ROOT/'map-fragment.html').read_text())
    page('photo-journal/index.html','photo-journal','Photo Journal · '+TITLE,'Browse the photographic archive and explore the named Nigerian research locations on an interactive map.',journal,styles=['journal-assets/journal.css'],scripts=['journal-assets/journal.js'])
    for key,entry in entries.items():
        page(f'photos/{key}/index.html','photo-journal',PHOTOS[key]['title']+' · Photo Journal',PHOTOS[key]['context'],entry,styles=['journal-assets/journal.css'],image=key)
    page('classroom/index.html', 'take-action', 'Discussion guide · '+TITLE,
         'An educator discussion guide about reliable drinking water access in rural Nigeria.', classroom())
    sitemap = DIST/'sitemap.xml'
    if REVIEW:
        sitemap.unlink(missing_ok=True)
        write('robots.txt', 'User-agent: *\nDisallow: /\n')
    else:
        paths = sorted(file.relative_to(DIST).as_posix().removesuffix('index.html') for file in DIST.rglob('index.html'))
        urls = ''.join(f'<url><loc>{e(ORIGIN + "/" + path)}</loc></url>\n' for path in paths)
        write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n')
        write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n')
    print(f'Built eight publication pages and {len(entries)} photographic records.')

if __name__=='__main__': main()
