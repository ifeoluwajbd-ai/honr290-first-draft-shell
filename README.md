# When the River Is the Only Choice

An independent photographic documentary by Ifeoluwa Ajibade about water access in rural Nigeria. This repository’s `publication` branch contains the public edition. The instructor’s deployed first draft uses `main`, preserved under `backup/instructor-draft-before-publication`.

## Read online or review locally

Live edition: https://when-the-river-is-the-only-choice.omonikeruth.chatgpt.site/

Download the ZIP for the private `publication` branch, extract the whole folder, and open `dist/index.html` in a browser. The documentary, photographs, local map, and research are included. Internet access is needed for original sources and the optional street layer.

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
- Photo sources, credit, license, verified dates and captions are in `content/photos.json` and `journal.py`. Keep photographs in `dist/images/` and give each photo one visual placement. Credit pages link readers to that placement.
- Map records live in `map-fragment.html`. Offline boundaries, attribution, and Leaflet live in `dist/map-assets/`. Preserve the distinction between a named locality, an approximate study area, and a published coordinate.
- The bundled styles and scripts under `dist/` are maintained source assets. HTML in `dist/` is generated.

Read [EDITORIAL.md](EDITORIAL.md) for the editorial changes and evidence policy.

## Move the publication to a separate Vercel project

1. In the Vercel account that will own the publication, check the project name `whentheriveristheonlychoice`, then `when-the-river`, then `theriverdocumentary`. HTTP checks returned `DEPLOYMENT_NOT_FOUND` for all three. Availability is confirmed only when Vercel accepts a name or domain assignment for that account.
2. Import the existing private GitHub repository into a **new** Vercel project. Grant Vercel access to that repository if needed. Choose the repository root, the **Other** framework preset, and the `publication` production branch. The versioned output directory is `dist`, with no Vercel build or install command.
3. Set the non-secret project environment variable `RIVER_PUBLICATION_PROJECT=1` in the **new project only**. The branch’s ignored-build command skips deployments for any project without that marker, including the original Vercel project if it sees this branch. The branch currently disables Vercel Git deployments. The existing public edition is hosted separately on Sites.
4. Once the selected HTTPS address is confirmed and the hosting move is approved, run `python3 build.py --public-origin https://<confirmed-host>` and `python3 verify.py`. That build writes the sitemap, canonical URLs, social preview metadata, and indexing rules. In the same branch, remove the temporary `git.deploymentEnabled.publication` flag from `vercel.json`. Push the release commit to `publication`.
5. In the new project, confirm a production deployment from `publication`. Verify the homepage, chapter links, map, photos, sitemap and social metadata without signing in. Leave `main` and the existing draft project alone.
