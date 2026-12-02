"""Build the Take Action Edition as ordinary HTML, leaving only progress and motion to JavaScript."""
import json
import subprocess
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / 'documentary-source'


def read_chapter(number):
    scenes = []
    for line in (SOURCE / f'chapter{number}.txt').read_text().splitlines():
        if line.startswith('@ '):
            title, _, visual = line[2:].partition(' | ')
            scene = {'title': title, 'visual': visual, 'text': []}
            scenes.append(scene)
            body = scene['text']
        elif line.startswith('> '):
            scene['id'], scene['label'] = line[2:].split(' | ')
        elif line.startswith('= '):
            body = scene.setdefault('recap', {}).setdefault(line[2:], [])
        elif line.startswith('? '):
            scene['prompt'] = line[2:]
        elif line.startswith('! '):
            scene['reflection'] = line[2:]
        elif line:
            body.append(line)
    return scenes


def build_documentary(nav, foot):
    chapters = [read_chapter(number) for number in range(1, 6)]
    photos = json.loads((SOURCE.parent / 'content' / 'photos.json').read_text())
    for photo in photos.values():
        photo['src'] = '../images/' + photo['file']
    inputs = [
        'const chapters = ' + json.dumps(chapters) + ';',
        'const photos = ' + json.dumps(photos) + ';',
        *((SOURCE / filename).read_text() for filename in
          ['research.js', 'editorial.js', 'geography.js', 'render.cjs']),
    ]
    story = subprocess.run(['node'], input='\n'.join(inputs), text=True,
                           capture_output=True, check=True).stdout
    return f'''<!doctype html>
<html lang="en" class="doc-page"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#142e29">
<title>The Documentary · When the River Is the Only Choice</title>
<meta name="description" content="Follow Amina through five chapters of a photographic documentary about the choices surrounding water access in rural Nigeria.">
<meta property="og:type" content="article"><meta property="og:title" content="When the River Is the Only Choice">
<meta property="og:description" content="A photographic documentary on rural Nigerian water access by Ifeoluwa Ajibade.">
<meta property="og:image" content="../images/river.webp">
<link rel="stylesheet" href="../assets/site.css"><link rel="stylesheet" href="../documentary-assets/documentary.css">
<script defer src="../assets/site.js"></script><script defer src="../documentary-assets/reader.js"></script>
</head><body>
{nav}
<div class="doc-frame">
<div class="mast"><a class="brand" href="#opening">The Documentary</a>
<nav aria-label="Documentary sections"><a href="#chapters">Chapters</a><a href="#study-locations">Study locations</a><a href="#research">Research</a><a href="#credits">Photo credits</a><a class="take-action-nav" href="#take-action">TAKE ACTION</a></nav>
<div class="reading-line" aria-hidden="true"></div></div>
<main id="main" tabindex="-1">{story}</main>
<footer><span>Ifeoluwa Ajibade · HONR 290 · Towson University</span>
<a href="../downloads/documentary.html" download>Download the earlier offline edition</a>
<a href="#opening">Back to the opening</a></footer></div>{foot}
</body></html>'''
