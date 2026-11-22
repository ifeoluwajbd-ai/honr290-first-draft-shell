# When the River Is the Only Choice

An interactive photographic documentary about rural water access in Nigeria. First draft by Ifeoluwa Ajibade for Towson University’s HONR 290 Honors Research Seminar.

## Review locally

Open `public/index.html` after extracting the full project, or serve the site over HTTP from the project root:

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

Visit http://127.0.0.1:8000. The site uses plain HTML, CSS and JavaScript and requires no install or build. Photos and map images are included. Links to citations, credits and organizations use the internet, and Contact opens the visitor’s email app.

## Design and editorial scope

The original shell established the fictional narrator Amina, five chapters, a credited Bakin Kogi sunrise and a clear separation between story and sources. Its single photograph and planned features made much of the documentary hard to assess. The separate educational publication demonstrated how image provenance, study methods, limits and geographic precision could support the story.

This rebuild uses the river as a full-bleed opening, then introduces Amina’s daily decisions through a quieter, paper-toned reader. Each short scene has a direct path to the relevant research. Native disclosures let readers compare two fictional water choices, expand study methods, and select among three mapped geographies. The photo journal groups six credited archival photographs, and the action page turns the borehole episode into a campus discussion. About and Contact are available from each footer. Existing page paths and chapter anchors remain available.

The scenes are deliberately short. The map covers one published village location, three local government areas and two states. It uses selected outlines from the educational publication’s Natural Earth and geoBoundaries/GRID3 data. Attribution appears beside the map. The existing educational publication remains a separate source project. Broader evidence coverage, the full narrative and further editorial review belong to the later phase.

## Edit and review

- Edit pages in `public/`, visual styles in `public/assets/style.css`, and the shared map and chapter behavior in `public/assets/site.js`.
- Test deep links, keyboard navigation, methods disclosures, both water choices and all three map entries. With JavaScript disabled, chapter links and native disclosures still work and each map entry includes its own labelled image.
- Review the homepage and interior pages at mobile and desktop widths. Check source URLs and read captions beside their images.
- Run `node --check public/assets/site.js` before committing JavaScript edits.

## History and Vercel

The uploaded shell is preserved in the local Git history at `backup/first-draft-upload`. The redesign is on `redesign/river-documentary`. The original GitHub repository was unavailable to the connected account during development. Compare its current default branch with the archived shell before applying the redesign commit to the actual repository. The bundle accompanies the review package and can be inspected with `git bundle list-heads river-review.bundle`.

Vercel can serve the checked-in `public/` output using the Other framework preset and the root `vercel.json`. Verify the project’s Git integration and production and preview deployment settings before pushing. If Git pushes trigger automatic previews, disable that behavior for the redesign branch before opening the PR. Keep the production branch unchanged until approval. The draft includes noindex metadata. After approval and deployment, verify the final URL and links from a signed-out browser.
