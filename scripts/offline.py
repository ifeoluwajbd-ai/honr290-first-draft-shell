"""Package the built website with the local map and photographic credits."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parent.parent
public = root/'prototype'
target = public/'downloads'/'publication-offline.zip'
target.parent.mkdir(parents=True, exist_ok=True)
with ZipFile(target, 'w', compression=ZIP_DEFLATED) as archive:
    for path in sorted(public.rglob('*')):
        if path.is_file() and path != target:
            name = path.relative_to(public)
            if name.as_posix() == 'offline/index.html':
                page = path.read_text().replace('../downloads/publication-offline.zip', '../START-HERE.txt')
                page = page.replace('Download the offline edition', 'Read the offline edition instructions')
                archive.writestr(name.as_posix(), page)
            else:
                archive.write(path, name)
    archive.write(root/'PHOTO-REGISTER.md', 'PHOTO-REGISTER.md')
    archive.writestr('START-HERE.txt', 'Open index.html in a browser. Keep all folders together. The documentary, gallery, credits and offline map are included. External articles, optional street tiles and sending email require internet access.\n')
