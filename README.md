# When the River Is the Only Choice

An independent photographic documentary by Ifeoluwa Ajibade about water access in rural Nigeria. The original Vercel project serves the current publication from `main`. The previous draft is preserved in Git under `backup/draft-before-site-consolidation`.

## Read online or review locally

Live edition: https://honr290-first-draft-shell.vercel.app/

Download the ZIP for the `main` branch, extract the whole folder, and open `dist/index.html` in a browser. The documentary, photographs, local map, and research are included. Internet access is needed for original sources and the optional street layer.

To serve the checked-in build locally:

```sh
python3 -m http.server 3000 --bind 127.0.0.1 --directory dist
```

## Edit and verify

Use Python 3.9 or newer and Node.js to regenerate the site, then review the affected pages:

```sh
python3 build.py
python3 verify.py
```

- Home, About, Contact, and common page metadata live in `build.py`.
- The five chapters and fictional comparisons live in `documentary-source/`.
- Study summaries, original citations, advocacy resources, and the discussion guide live in `evidence.py`.
- Photo sources, credit, license, verified dates and captions are in `content/photos.json` and `journal.py`. Keep photographs in `dist/images/` and give each journal item an image and an individual credit page.
- Map records live in `map-fragment.html`. Offline boundaries, attribution, and Leaflet live in `dist/map-assets/`. Preserve the distinction between a named locality, an approximate study area, and a published coordinate.
- The bundled styles and scripts under `dist/` are maintained source assets. HTML in `dist/` is generated.

Read [EDITORIAL.md](EDITORIAL.md) for the editorial changes and evidence policy.

## Deploy updates

Build with the live site's origin and verify the generated files before pushing to `main`.

```sh
python3 build.py --public-origin https://honr290-first-draft-shell.vercel.app
python3 verify.py
```

The existing Vercel project serves `dist` with a static configuration. The redirects in `vercel.json` keep older draft page links working.

After publication, open the Photo Journal on the live site and verify that a collection entry opens its full photograph and credit. Older links such as `/journal.html` should redirect to their corresponding publication pages.
