# When the River Is the Only Choice

Independent photographic documentary by Ifeoluwa Ajibade on water access in rural Nigeria. This branch is the private Astro prototype. The live Vercel site continues to serve the preceding publication.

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
| `publication-astro` | Experimental homepage, Photo Journal and offline edition, with the rest of the publication carried forward. |

## Maintain the publication

- Reusable Astro layout and navigation live in `src/layouts/Edition.astro`. The homepage, Photo Journal and Offline edition live in `src/pages/`.
- Edit narrative chapters and decision comparisons in `documentary-source/`. Update research, action and classroom text in `evidence.py`.
- Keep original filenames, credits, licenses, dates, modifications and alternative text in `content/photos.json`; keep journal contexts and editorial sequences in `journal.py` and the Astro journal page. See [PHOTO-REGISTER.md](PHOTO-REGISTER.md).
- Update location records in `map-fragment.html` and preserve source precision. The Leaflet library and geographic data live in `dist/map-assets/`.
- `scripts/stage.py` rebuilds established pages into a disposable static input. `dist/` contains maintained photos and scripts. Astro writes `prototype/`; do not hand-edit generated HTML.
- Run the build and inspect the affected routes. Preservation and editorial decisions are recorded in [DEVELOPMENT.md](DEVELOPMENT.md).

## Separate Vercel launch after approval

1. In the Vercel account, create a separate project using this same private GitHub repository. Choose `publication-astro` as the production branch, **Astro**, Node 24, `npm ci`, `npm run build`, and `prototype` as the output directory. An authenticated availability check is needed to claim a subdomain. The preferred names checked returned `DEPLOYMENT_NOT_FOUND`; this indicates no reachable deployment and does not prove assignability.
2. Set `PUBLICATION_ORIGIN` to the exact assigned HTTPS origin, without a trailing slash. The release build generates canonical URLs, Open Graph previews, structured data, sitemap and indexable robots rules. Without that variable, the prototype uses noindex and blocks crawlers.
3. After approval, enable deployment for the publication branch in `vercel.json` and verify the finished site in a signed-out browser. If a Vercel project sees multiple branches from this repository, scope its production branch carefully. Restore the academic Vercel project by setting its production branch to the independently deployable `first-draft` and deploying that branch. Do not move or reset `main` to restore the draft. Preserve the first draft's existing noindex directives.
4. In Google Search Console, add a **URL prefix** property for the exact public origin and choose **HTML tag** verification. Put the tag's content value in `GOOGLE_SITE_VERIFICATION` in the publication project and redeploy. Verify ownership, submit `sitemap.xml` under **Sitemaps**, then use **URL Inspection → Request indexing** for the homepage and journal. Do not submit the draft's sitemap.
5. In Bing Webmaster Tools, add the exact public URL and import the verified Search Console property, or use the HTML meta-tag option. Put the token in `BING_SITE_VERIFICATION`, redeploy, verify, then submit the sitemap. Indexing is decided by each search engine.
