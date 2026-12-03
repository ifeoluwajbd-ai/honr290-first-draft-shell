# When the River Is the Only Choice

Independent photographic documentary by Ifeoluwa Ajibade on water access in rural Nigeria. This branch builds the independent final edition. The original HONR 290 Vercel project serves the instructor edition from main.

## Build and review

Requires Node 24 and Python 3.9 or newer.

```sh
npm ci
npm run build
npm run preview
```

The build audits local links and produces `prototype/`. Open `prototype/index.html` directly for an offline reading check. A zipped reading edition is generated at `prototype/downloads/publication-offline.zip`.

## Versions in this repository

| Ref | Contents |
| --- | --- |
| `first-draft` | Original shell from commit `b0674b9`, also tagged `backup/first-draft-before-redesign`. The pages contain draft noindex metadata. |
| `redesign/river-documentary` | Redesigned academic draft from the first pull request. |
| `backup/draft-before-site-consolidation` | The deployed academic redesign immediately before consolidation, commit `fae3cde`. |
| `publication` | Earlier separate public edition before the photo-record fix. |
| `main`, `backup/publication-before-astro` | The live static publication immediately before this experiment, commit `f7bd7e5`. |
| `publication-astro` | Final Astro homepage, chapter reader, Field Guide, Photo Journal and offline edition. |

## Maintain the publication

- Reusable Astro layout and navigation live in `src/layouts/Edition.astro`. The homepage, Photo Journal and Offline edition live in `src/pages/`.
- Edit narrative chapters and decision comparisons in `documentary-source/`. Update research, action and classroom text in `evidence.py`.
- Keep original filenames, credits, licenses, dates, modifications and alternative text in `content/photos.json`; keep journal contexts and editorial sequences in `journal.py` and the Astro journal page. See [PHOTO-REGISTER.md](PHOTO-REGISTER.md).
- Update location records in `map-fragment.html` and preserve source precision. The Leaflet library and geographic data live in `dist/map-assets/`.
- `scripts/stage.py` rebuilds established pages into a disposable static input. `dist/` contains maintained photos and scripts. Astro writes `prototype/`; do not hand-edit generated HTML.
- Run the build and inspect the affected routes. Preservation and editorial decisions are recorded in [DEVELOPMENT.md](DEVELOPMENT.md).

## Final edition deployment

The project uses Node 24, Astro, `npm ci`, `npm run build`, and the `prototype` output directory. Set the production `PUBLICATION_ORIGIN` to the exact HTTPS origin. The release build generates canonical URLs, social previews, structured data and a sitemap. Set `RIVER_FINAL_PROJECT=1` on the separate final project. The branch’s ignored-build command skips builds on projects without that marker.

1. In Google Search Console, add a **URL prefix** property for the exact public origin and choose **HTML tag** verification. Put the tag's content value in `GOOGLE_SITE_VERIFICATION` in the publication project and redeploy. Verify ownership, submit `sitemap.xml` under **Sitemaps**, then use **URL Inspection → Request indexing** for the homepage and journal. Do not submit the draft's sitemap.
2. In Bing Webmaster Tools, add the exact public URL and import the verified Search Console property, or use the HTML meta-tag option. Put the token in `BING_SITE_VERIFICATION`, redeploy, verify, then submit the sitemap. Indexing is decided by each search engine.
