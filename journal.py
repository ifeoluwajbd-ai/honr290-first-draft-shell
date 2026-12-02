"""The photographic archive. Source credits and image filenames come from the documentary."""
from dataclasses import dataclass
from html import escape


@dataclass(frozen=True)
class Record:
    title: str
    group: str
    place: str
    subject: str
    study: str
    relation: str
    connection: str
    chapter: int
    map_query: str = ''


SITE = 'Study photograph'
REGIONAL = 'Regional context'
THEMATIC = 'Thematic connection'
RIVERS = 'Rivers and landscapes'
COLLECT = 'Water collection'
WORK = 'Household and community life'
SYSTEM = 'Water infrastructure'
SAMPLES = 'Water samples'
MOVE = 'Carrying and transport'
BROAD = 'Nigeria, locality unspecified'
TINDA = 'Tinda Village, Dukku, Gombe State'
GOMBE = 'Gombe State'
NORTH = 'Northern Nigeria'
STUDIES = {
    'wada': 'Wada et al. (2021)',
    'aikowe': 'Aikowe and Mazancová (2021)',
    'ordinioha': 'Ordinioha (2011)',
    'isukuru': 'Isukuru et al. (2024)',
    'beshiru': 'Beshiru et al. (2018)',
}
CHAPTERS = [
    'The Empty Bucket', 'The Cost of a Choice', 'The Borehole That Stopped Working',
    'Who Gets a Say?', 'Beyond the First Drop',
]
# The catalog deliberately omits records whose existing credit does not establish their location.
RECORDS = {
    'tinda0': Record('At the main water source', GOMBE, TINDA, COLLECT, 'wada', SITE,
        'The researchers included this photograph as Plate 1A in their Tinda case study. They identified a dam as the main source and documented the other sources available to residents.', 1, 'place=tinda'),
    'tinda1': Record('The well at Tinda', GOMBE, TINDA, SYSTEM, 'wada', SITE,
        'Plate 1B shows the well the authors examined in Tinda. Their field observations and sample analysis give the photograph its water-quality context.', 1, 'place=tinda'),
    'tinda2': Record('A surface-water sample', GOMBE, TINDA, SAMPLES, 'wada', SITE,
        'The authors used Plate 1C to show the appearance of a surface-water sample from their study. Their measurements are the source for claims about water quality.', 1, 'place=tinda'),
    'tinda3': Record('A well-water sample', GOMBE, TINDA, SAMPLES, 'wada', SITE,
        'Plate 1D records how the sample from the Tinda well looked. The study describes the tests the researchers used to assess the water.', 1, 'place=tinda'),
    'orle': Record('A bend in the River Orle', 'Edo State', 'Osihomole village, near Auchi, Edo North', RIVERS, 'beshiru', REGIONAL,
        'Beshiru and colleagues tested water from five Edo North rivers. The photographer places this view of the Orle at Osihomole. A match to one of the study’s sampling locations has not been verified.', 1, 'region=edo-north'),
    'agbere': Record('At the waterside in Agbere', 'Bayelsa State', 'Agbere, Sagbama, Bayelsa State', RIVERS, 'ordinioha', REGIONAL,
        'Ordinioha examined water facilities in selected riverine communities in Bayelsa and Rivers states. The photograph documents Agbere’s waterside. The study does not establish that Agbere was among the communities surveyed.', 3, 'region=niger-delta'),
    'etche': Record('On a river in Etche', 'Rivers State', 'Etche, Rivers State; village unspecified', RIVERS, 'ordinioha', REGIONAL,
        'Ordinioha’s facility study provides context for water supply in selected riverine communities in this state. The source of the photograph names Etche. It does not identify a village surveyed in the study.', 4, 'region=niger-delta'),
    'lokoja': Record('Lokoja from Mount Patti', 'Kogi State', 'Mount Patti, Lokoja, Kogi State', RIVERS, 'aikowe', REGIONAL,
        'The photograph looks over the state capital. Aikowe and Mazancová studied water-source choices elsewhere in Kogi State, in Dekina, Ankpa and Omala local government areas.', 2, 'region=eastern-kogi'),
    'gombe': Record('A water cart in Jekadafari', GOMBE, 'Layin Yarabawa, Jekadafari, Gombe city, Gombe State', MOVE, 'wada', REGIONAL,
        'The cart is documented in urban Gombe. In Tinda, elsewhere in the same state, Wada and colleagues studied which sources a rural community could use.', 2, 'region=gombe'),
    'pump': Record('The hand pump in Irawo', 'Oyo State', 'Irawo, Atisbo, Oyo State', SYSTEM, 'ordinioha', THEMATIC,
        'This view records the design of a hand-operated pump in Oyo. Ordinioha’s study in the Niger Delta examined a separate question: which facilities were working when researchers visited?', 3),
    'commission': Record('A tap-water project opens', 'Plateau State', 'Fudawa/Gondola community, Jos, Plateau State', SYSTEM, 'ordinioha', THEMATIC,
        'The photographer documented an opening in Jos. Ordinioha’s work in other communities raises the question that comes later: how many facilities are still in use when someone returns to check?', 5),
    'drill': Record('Drilling for water in Uyo', 'Akwa Ibom State', 'Uyo, Akwa Ibom State', SYSTEM, 'ordinioha', THEMATIC,
        'Drilling is one stage of providing water. The study of facilities in Bayelsa and Rivers states examined the different task of keeping an installed system usable over time.', 3),
    'river': Record('Dawn on the Bakin Kogi River', 'Kaduna State', 'Zangon Kataf, Kaduna State', RIVERS, 'beshiru', THEMATIC,
        'This Kaduna landscape opens the documentary. Beshiru and colleagues sampled rivers in Edo North. Their study illustrates what testing can tell us about a river beyond what a photograph can show.', 1),
    'riverEnd': Record('Sunset on the Ogun River', 'Ogun River', 'Ogun River, Nigeria; stretch unspecified', RIVERS, 'beshiru', THEMATIC,
        'This waterway closes the narrative. The research on river quality cited in the documentary concerns five rivers in Edo North. The Ogun River photograph carries no site-specific water-quality finding.', 5),
    'household': Record('Preparing ingredients for a meal', 'Niger Delta', 'Niger Delta, Nigeria; community unspecified', WORK, 'ordinioha', REGIONAL,
        'The photographer places this meal preparation in the Niger Delta. Ordinioha studied drinking-water supplies in selected riverine communities there. The identity of the photographed community in relation to that sample is unknown.', 2, 'region=niger-delta'),
    'borno': Record('An outdoor gathering in Borno', 'Borno State', 'Borno State, Nigeria; village unspecified', WORK, 'isukuru', THEMATIC,
        'The photograph documents a public event in Borno. Isukuru and colleagues discuss the role of community and institutional participation in water planning. The purpose of this particular event is undocumented.', 4),
    'collection': Record('Containers at a collection point', NORTH, 'Northern Nigeria; locality unspecified', COLLECT, 'aikowe', THEMATIC,
        'The photograph records people and containers at a collection point. In eastern Kogi, Aikowe and Mazancová investigated the sources households used and reported the types of containers people carried.', 1),
    'walk': Record('Carrying water past the houses', NORTH, 'Northern Nigeria; locality unspecified', MOVE, 'aikowe', THEMATIC,
        'Aikowe and Mazancová asked households in Kogi about traveling to water sources. This northern Nigerian photograph shows how containers are carried. The length of this particular walk is unknown.', 2),
    'welltool': Record('Equipment for drawing well water', NORTH, 'Northern Nigeria; locality unspecified', SYSTEM, 'wada', THEMATIC,
        'The photographer identifies the object as equipment for fetching well water. Wada and colleagues documented a well in Tinda. The equipment pictured here belongs to a separate photographic record.', 1),
    'bucket': Record('Water poured into a bucket', BROAD, BROAD, COLLECT, 'aikowe', THEMATIC,
        'Aikowe and Mazancová describe how people in the Kogi study collected water in buckets and larger vessels. This household photograph illustrates the equipment involved. Its location is documented only to country level.', 1),
    'riverFetch': Record('Collecting from a riverbank', BROAD, BROAD, COLLECT, 'beshiru', THEMATIC,
        'Beshiru and colleagues examined the quality of river water used for domestic purposes in Edo North. The waterway in this photograph is unnamed, and its quality cannot be inferred from the image.', 1),
    'distance': Record('Buckets on an unpaved road', BROAD, BROAD, MOVE, 'aikowe', THEMATIC,
        'The photographer describes children taking water home. Aikowe and Mazancová examined travel to water sources in Kogi. The photograph supplies neither a travel time nor a distance for this journey.', 2),
    'meetingActual': Record('A meeting in a courtyard', BROAD, BROAD, WORK, 'isukuru', THEMATIC,
        'Isukuru and colleagues discuss collaboration in addressing water challenges. The image documents a gathering. The original caption does not establish what the participants discussed.', 4),
    'vendors': Record('Carts at a borehole', BROAD, BROAD, MOVE, 'aikowe', THEMATIC,
        'The photographer identifies the carts as belonging to water vendors. Aikowe and Mazancová’s research in Kogi examines how households choose their sources. This photograph has no documented connection to the people in that study.', 5),
    'carry': Record('Collecting at a public borehole', BROAD, BROAD, COLLECT, 'ordinioha', THEMATIC,
        'The photographer documents water collection at a borehole. Ordinioha examined how reliably facilities worked in selected riverine communities. The photograph does not identify one of those facilities.', 3),
    'transport': Record('Jerrycans in a cart', BROAD, BROAD, MOVE, 'aikowe', THEMATIC,
        'Travel to a water source was part of the Kogi household study. This photograph documents one means of moving water in Nigeria, without identifying a particular route or destination.', 2),
}


def attr(text):
    return escape(str(text), quote=True)


def make_links(photo):
    return (f'<a href="{attr(photo["source"])}">{escape(photo.get("provider", "Wikimedia Commons"))}</a>'
            f' <span aria-hidden="true">·</span> <a href="{attr(photo["licenseUrl"])}">{escape(photo["license"])}</a>')


def image(photo, prefix, eager=False):
    name = photo['file']
    attrs = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{prefix}images/{attr(name)}" width="{int(photo["width"])}" height="{int(photo["height"])}" '
            f'alt="{attr(photo["alt"])}" {attrs} decoding="async">')


def card(key, record, photo, featured):
    plate = '' if featured else f'<div class="jr-card-image">{image(photo, "../")}</div>'
    return f'''<li id="photo-{attr(key)}" class="jr-card{' jr-card-featured' if featured else ''}" data-place="{attr(record.group)}" data-subject="{attr(record.subject)}" data-relation="{attr(record.relation)}">
      <a class="jr-card-open" href="../photos/{attr(key)}/index.html">
        {plate}<div class="jr-card-copy">
          <p class="jr-place">{escape(record.place)}</p>
          <h3>{escape(record.title)}</h3>
          <p class="jr-byline">{escape(photo["author"])} <span aria-hidden="true">·</span> {escape(photo["license"])}</p>
        </div>
      </a>
    </li>'''


def select(label, name, items, all_text):
    options = ''.join(f'<option value="{attr(item)}">{escape(item)}</option>' for item in sorted(set(items)))
    return f'<label class="jr-filter">{label}<select name="{name}"><option value="">{all_text}</option>{options}</select></label>'


def entry(record, photo, placement):
    original_label = 'View the published plate' if record.relation == SITE else 'View the original file record'
    body_caption = photo['context'].split(' Àlàáfíà is fictional.')[0]
    contextual_map = ''
    if record.map_query:
        contextual_map = (f' <a href="../../photo-journal/index.html?{record.map_query}#map">'
                          + ('Locate Tinda on the map' if record.relation == SITE else 'View the related study area on the map') + '</a>')
    source_link = f'<a href="{attr(photo["source"])}">{original_label}</a>'
    photo_label = "See the photograph in the publication" if placement.startswith("../../") else original_label
    subject = escape(record.subject)
    return f'''<article class="jr-entry">
      <header class="jr-entry-intro">
        <a class="jr-back" href="../../photo-journal/index.html#photographs">Photo Journal</a>
        <p class="jr-place">{escape(record.place)}</p>
        <h1>{escape(record.title)}</h1>
        <p class="jr-byline">{escape(photo['author'])} <span aria-hidden="true">·</span> {subject}</p>
      </header>
      <div class="jr-entry-caption">
        <p>{escape(body_caption)}</p>
        <p><a href="{attr(placement)}">{photo_label}</a></p>
      </div>
      <div class="jr-entry-bottom">
        <section aria-labelledby="jr-research">
          <p class="jr-label">{escape(record.relation)}</p>
          <h2 id="jr-research">Research connection</h2>
          <p class="jr-connection">{escape(record.connection)}</p>
          <div class="jr-entry-links"><a href="../../research/index.html#source-{attr(record.study)}">Read {escape(STUDIES[record.study])}</a>{contextual_map}
          <a href="../../documentary/index.html#chapter-{record.chapter}">Chapter {record.chapter} · {escape(CHAPTERS[record.chapter-1])}</a></div>
        </section>
        <section class="jr-facts" aria-labelledby="jr-source">
          <h2 id="jr-source">Photograph record</h2>
          <dl>
            <div><dt>Original title</dt><dd>{escape(photo['title'])}</dd></div>
            <div><dt>{'Published credit' if record.relation == SITE else 'Creator'}</dt><dd>{escape(photo['author'])}</dd></div>
            <div><dt>Location</dt><dd>{escape(record.place)}</dd></div>
            <div><dt>Source</dt><dd>{source_link}</dd></div>
            <div><dt>Reuse license</dt><dd><a href="{attr(photo["licenseUrl"])}">{escape(photo["license"])}</a></dd></div>
            <div><dt>Image preparation</dt><dd>{escape(photo['changes'])} The publication may crop the image for display.</dd></div>
          </dl>
        </section>
      </div>
    </article>'''


def build(photos, placements):
    hero_key = 'tinda0'
    hero = photos[hero_key]
    placements = {**placements, hero_key: '../../photo-journal/index.html#journal-cover'}
    # Keep previously shared records available while curating the gallery.
    archive_only = {'borno', 'meetingActual', 'transport'}
    keys = [key for key in RECORDS if key not in archive_only]
    leads = [key for key in keys if key not in placements]
    references = [key for key in keys if key in placements]
    features = [card(key, RECORDS[key], photos[key], key in placements) for key in leads + references]
    records = list(RECORDS.values())
    archive = f'''<header class="jr-hero">
      <div class="jr-hero-copy">
        <h1>Photo Journal</h1>
        <p>See where water is collected, carried and shared. Each photograph has a place, a source and a connection to the research.</p>
        <nav class="jr-jumps" aria-label="Photo Journal sections"><a href="#photographs">Browse photographs</a><a href="#map">Explore the map</a></nav>
      </div>
      <figure class="jr-hero-figure" id="journal-cover">
        {image(hero, '../', eager=True)}
        <figcaption><a href="../photos/tinda0/index.html">Main water source, Tinda Village · Plate 1A</a><span>{escape(hero['author'])} / {make_links(hero)}</span></figcaption>
      </figure>
    </header>
    <!--MAP-->
    <section class="jr-archive" id="photographs" aria-labelledby="jr-archive-title">
      <div class="jr-archive-intro"><h2 id="jr-archive-title">The photographs</h2>
      <p>Browse documented water sources, transport and infrastructure. Each record includes a caption, the creator’s credit and a link to the photograph in the publication.</p></div>
      <form class="jr-controls" id="jr-filters" hidden>
        {select('Place', 'place', [r.group for r in records], 'All places')}
        {select('Subject', 'subject', [r.subject for r in records], 'All subjects')}
        {select('Research connection', 'relation', [r.relation for r in records], 'All connections')}
        <button type="reset">Clear filters</button>
      </form>
      <p class="jr-count" id="jr-count" role="status">{len(keys)} photographs</p>
      <p class="jr-empty" id="jr-empty" hidden>No photographs match these filters. Choose another place or subject, or clear the filters.</p>
      <ul class="jr-grid" id="jr-grid">{''.join(features)}</ul>
    </section>'''
    return archive, {
        key: entry(record, photos[key], placements.get(key, photos[key]['source'] if key in archive_only
                                                        else f'../../photo-journal/index.html#photo-{key}'))
        for key, record in RECORDS.items()
    }
