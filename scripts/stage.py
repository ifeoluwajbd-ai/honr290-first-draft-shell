"""Build the established reader, atlas and records into Astro's static input."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from html import escape

root = Path(__file__).resolve().parent.parent
stage = root / '.prototype-input'
output = stage / 'public'
shutil.rmtree(stage, ignore_errors=True)
shutil.copytree(root / 'dist', output)
env = {**os.environ, 'RIVER_OUTPUT_DIR': str(output), 'RIVER_ASTRO': '1'}
origin = os.environ.get('PUBLICATION_ORIGIN')
args = ['--public-origin', origin] if origin else []
subprocess.run([sys.executable, 'build.py', *args], cwd=root, env=env, check=True)
journal = output / 'photo-journal/index.html'
parts = journal.read_text().split('<!--archive-start-->')
if len(parts) != 2 or '<!--archive-end-->' not in parts[1]:
    raise SystemExit('The Photo Journal archive fragment is missing.')
(stage/'archive.html').write_text(parts[1].split('<!--archive-end-->',1)[0])
if origin:
    sitemap = output / 'sitemap.xml'
    text = sitemap.read_text()
    sitemap.write_text(text.replace('</urlset>',f'<url><loc>{escape(origin)}/offline/</loc></url>\n</urlset>'))
(output/'index.html').unlink()
journal.unlink()
