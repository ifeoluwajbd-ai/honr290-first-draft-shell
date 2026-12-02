# When the River Is the Only Choice

A seven-page educational publication by Ifeoluwa Ajibade, developed for Towson University’s HONR 290. The map is part of the Photo Journal. Visible photographs have one placement across the publication. Journal records preserve permanent credit links and point readers to the photograph in context.

## Review on your computer

Extract the entire ZIP, then open dist/index.html in a browser. Keep the folders together. The documentary, photographs, research, and map geography are included locally. External reading, advocacy links, and the optional street layer require internet access. The Contact page prepares an email in the visitor’s email app. A text download is available if an email app is unavailable.

## Editing

The publication uses static HTML, CSS and JavaScript. The prepared dist folder can be hosted directly. To regenerate HTML after edits, install Python 3 and Node.js, then run:

    python3 build.py
    python3 verify.py

Edit the main pages in build.py, the five chapters in documentary-source/, cited findings and action resources in evidence.py, and the archive in journal.py. The shared photographic catalog is content/photos.json. The editor’s address is in content/contact.json. The downloadable standalone documentary is the preserved preceding edition. Its embedded assets are independent of edits to the publication.

The map’s accessible location records and references are in map-fragment.html. The bundled Leaflet library, geographic outlines, map behavior, and optional online background configuration are in dist/map-assets/. Preserve geographic precision and source links when adding places. The rest of the shared styles, photos and scripts under dist/ are maintained source assets as well as release files. Keep a copy of the whole project.

## Public hosting after editorial approval

Upload the contents of dist/ as a static website on Cloudflare Pages, or use the same directory on another static host. Keep paths and folder names intact to preserve entry links. No database, form-processing account or API key is required for the bundled research map. Before public release, review the contact address, credits, third-party links and tile-provider terms for the expected traffic. Configure a suitable provider or leave the online layer disabled for higher traffic. Check the map on the actual public domain. Rebuild and verify the final output before publishing. Preserve the photo licenses and dataset acknowledgments. The project ZIP does not include private survey files.
