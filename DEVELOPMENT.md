# Development and rhetorical rationale notes

## Framework decision

Astro adds reusable layouts, components and static metadata without browser hydration for the editorial pages. The homepage, chapter reader, Field Guide, Photo Journal and offline landing page put that to use. The existing Python and JavaScript pipeline remains responsible for the narrative text, study summaries, photo records and atlas. Astro wraps the full narrative in a distinct reading layout with a progress indicator and chapter navigation, and publishes independently shareable trade-off scenarios in the Field Guide. Those pages already carry stable anchors and work without JavaScript. A full second rewrite would create migration work without an equivalent reader benefit. This prototype tests the split pipeline before a production decision.

## Implemented documentary conventions

1. **A sequence builds the argument.** The Photo Journal opens at a documented water source, moves to collection and transport, then shows a failed borehole. Each transition changes what the reader is looking for.
2. **Captions explain what the camera can establish.** The Tinda photo is an actual study plate. The paired transport images have separate origins and no measured trip times. The broken pump's condition comes from the photographer's own record.
3. **Individual frames remain traceable.** Caption credits lead to full photo records with the source, license, location, edits, and related studies or photographs.

## Implemented rhetorical choices

1. The homepage leads with people collecting water. Putting the collection scene beside the question about realistic options invites the wider public into an everyday practical problem.
2. The journal pairs a borehole collection scene with a bicycle used to carry water. The pairing shows that access also includes moving water home, giving students something concrete to discuss alongside the Kogi study.
3. The article and map link to the same Jigawa reporting record. Showing a state outline with the scale labeled helps readers distinguish a reported location from a verified water-point coordinate.
4. A text-first evidence guide and offline package let educators use the photos and studies in a classroom without relying on an internet connection.

## Evidence and limits

The Project 3 essay, annotated bibliography and research synthesis informed the distinctions between affordability, source choice and maintenance. The revised source records use original published studies and UNICEF reporting. No coursework survey data is shipped. The photo register records the added open-license photograph and why weaker scenes were removed from the curated archive. Existing credit pages remain recoverable. Copyright-restricted photos documenting flood response and local repairs are linked at their publishers. Where an older source does not give a verified date or exact locality, the record retains that uncertainty.
