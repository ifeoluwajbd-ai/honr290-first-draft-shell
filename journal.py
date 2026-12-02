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
    'broken': Record('A borehole out of use', BROAD, BROAD, SYSTEM, 'ordinioha', THEMATIC,
        'The creator identifies this borehole as nonfunctional. This image supplies a concrete example of the condition the Niger Delta inventory measured elsewhere.', 3),
    'community': Record('An August Meeting', BROAD, BROAD, WORK, 'isukuru', THEMATIC,
        'The source identifies an August Meeting, where Igbo women gather to discuss community development. The agenda in this particular photograph does not establish a water project.', 4),
    'facility': Record('A community water point', BROAD, BROAD, SYSTEM, 'ordinioha', THEMATIC,
        'The photograph documents a water point. The facility survey shows why a photograph of installed taps needs separate evidence about operation and maintenance.', 5),
    'shakwatu': Record('A public borehole in Shakwatu', 'Niger State', 'Shakwatu village, Shiroro LGA, Niger State', SYSTEM, 'ordinioha', THEMATIC,
        'An inventory starts by documenting what exists. Ordinioha went further and inspected whether facilities were working in a different set of communities in the Niger Delta.', 3),
    'atakmawai': Record('Collecting water in Atakmawai', 'Kaduna State', 'Atakmawai village, Kaduna State', COLLECT, 'aikowe', THEMATIC,
        'The photograph documents collection at one borehole. The Kogi study examined why households in three other areas chose among sources, including the time and distance involved.', 2),
    'kagarawal': Record('A solar borehole in Kagarawal', GOMBE, 'Kagarawal, Shamaki Ward, Gombe LGA, Gombe State', SYSTEM, 'wada', REGIONAL,
        'The solar installation is documented elsewhere in Gombe State. The Tinda case study records a different set of sources and the affordability of packaged water there.', 5),
    'igbo_borehole': Record('Collecting water from a borehole', BROAD, 'Nigeria, exact locality unreported', COLLECT, 'aikowe', THEMATIC,
        'The photographer identifies the source as a borehole. The photograph documents collection. The eastern Kogi study examines why households in a different study area chose among water sources.', 2),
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


def card(key, record, photo):
    plate = f'<div class="jr-card-image">{image(photo, "../")}</div>'
    index_terms = ' '.join((photo['title'], photo['context'], photo['author']))
    return f'''<li id="photo-{attr(key)}" class="jr-card" data-query="{attr(index_terms)}" data-place="{attr(record.group)}" data-subject="{attr(record.subject)}" data-relation="{attr(record.relation)}">
      <a class="jr-card-open" href="../photos/{attr(key)}/index.html">
        {plate}<div class="jr-card-copy">
          <p class="jr-place">{escape(record.place)}</p>
          <h3>{escape(record.title)}</h3>
          <p class="jr-caption">{escape(record.connection)}</p><p class="jr-byline">{escape(photo["author"])} <span aria-hidden="true">·</span> {escape(photo["license"])}</p>
        </div>
      </a>
    </li>'''


def select(label, name, items, all_text):
    options = ''.join(f'<option value="{attr(item)}">{escape(item)}</option>' for item in sorted(set(items)))
    return f'<label class="jr-filter">{label}<select name="{name}"><option value="">{all_text}</option>{options}</select></label>'


def entry(key, record, photo, placement):
    original_label = 'View the published plate' if record.relation == SITE else 'View the original file record'
    body_caption = photo['context'].split(' Àlàáfíà is fictional.')[0]
    contextual_map = ''
    if record.map_query:
        contextual_map = (f' <a href="../../photo-journal/index.html?{record.map_query}#map">'
                          + ('Locate Tinda on the map' if record.relation == SITE else 'View the related study area on the map') + '</a>')
    source_link = f'<a href="{attr(photo["source"])}">{original_label}</a>'
    scene_link = (f'\n      <p class="jr-scene-link"><a href="{attr(placement)}">See the photograph in context</a></p>'
                  if placement else '')
    date = f'<div><dt>Date</dt><dd>{escape(photo["date"])}</dd></div>' if photo.get('date') else ''
    related = [other for other, candidate in RECORDS.items()
               if other != key and candidate.study == record.study and candidate.subject == record.subject][:3]
    if not related:
        related = [other for other, candidate in RECORDS.items()
                   if other != key and candidate.study == record.study][:2]
    related_links = ' · '.join(
        f'<a href="../{attr(other)}/index.html">{escape(RECORDS[other].title)}</a>' for other in related
    )
    subject = escape(record.subject)
    return f'''<article class="jr-entry">
      <header class="jr-entry-intro">
        <a class="jr-back" href="../../photo-journal/index.html#photographs">Photo Journal</a>
        <p class="jr-place">{escape(record.place)}</p>
        <h1>{escape(record.title)}</h1>
        <p class="jr-byline">{escape(photo['author'])} <span aria-hidden="true">·</span> {subject}</p>
      </header>
      <figure class="jr-entry-figure">
        <div class="jr-plate">{image(photo, "../../", eager=True)}</div>
        <figcaption>{escape(body_caption)} <span class="jr-credit">{escape(photo['author'])} / {make_links(photo)}</span></figcaption>
      </figure>{scene_link}
      <div class="jr-entry-bottom">
        <section aria-labelledby="jr-research">
          <p class="jr-label">{escape(record.relation)}</p>
          <h2 id="jr-research">Research connection</h2>
          <p class="jr-connection">{escape(record.connection)}</p>
          <p><strong>Related photographs</strong><br>{related_links}</p>
          <div class="jr-entry-links"><a href="../../research/index.html#source-{attr(record.study)}">Read {escape(STUDIES[record.study])}</a>{contextual_map}
          <a href="../../documentary/index.html#chapter-{record.chapter}">Chapter {record.chapter} · {escape(CHAPTERS[record.chapter-1])}</a></div>
        </section>
        <section class="jr-facts" aria-labelledby="jr-source">
          <h2 id="jr-source">Photograph record</h2>
          <dl>
            <div><dt>Original title</dt><dd>{escape(photo['title'])}</dd></div>
            <div><dt>{'Published credit' if record.relation == SITE else 'Creator'}</dt><dd>{escape(photo['author'])}</dd></div>
            <div><dt>Location</dt><dd>{escape(record.place)}</dd></div>{date}
            <div><dt>Source</dt><dd>{source_link}</dd></div>
            <div><dt>Reuse license</dt><dd><a href="{attr(photo["licenseUrl"])}">{escape(photo["license"])}</a></dd></div>
            <div><dt>Image preparation</dt><dd>{escape(photo['changes'])} The publication may crop the image for display.</dd></div>
          </dl>
        </section>
      </div>
    </article>'''


def build(photos, placements):
    # Keep previously shared records available while curating the gallery.
    archive_only = {'borno', 'meetingActual', 'transport'}
    keys = [key for key in RECORDS if key not in archive_only]
    collections = [
        ('sources', 'At the source', 'The Tinda study photographed water sources and samples. These records show what researchers saw. The measurements, alongside the photographs, establish water quality.',
         ['tinda0','tinda1','tinda2','tinda3','welltool','riverFetch']),
        ('journey', 'The work of getting water', 'Vessels, carts and hands record the work between a source and a household. Each entry describes how much is known about that particular journey.',
         ['atakmawai','collection','walk','distance','gombe','vendors','carry','igbo_borehole']),
        ('repair', 'Building and keeping water working', 'A pump, a new installation and a public opening can show different stages of a water project. Condition, water quality and who can make repairs require separate evidence.',
         ['shakwatu','pump','broken','drill','kagarawal','facility','commission']),
    ]
    sections = []
    for slug, title, description, collection_keys in collections:
        cards = ''.join(card(key, RECORDS[key], photos[key])
                        for key in collection_keys if key in keys)
        sections.append(f'<section class="jr-collection" id="{slug}"><header><h3>{escape(title)}</h3><p>{escape(description)}</p></header><ul class="jr-grid">{cards}</ul></section>')
    records = [RECORDS[key] for _, _, _, collection_keys in collections for key in collection_keys if key in keys]
    archive = f'''<header class="jr-hero jr-hero-index" id="journal-cover">
      <div class="jr-hero-copy">
        <h1>Photo Journal</h1>
        <p>See where water is collected, carried and shared. Each photograph has a place, a source and a connection to the research.</p>
        <nav class="jr-jumps" aria-label="Photo Journal sections"><a href="#photographs">Browse photographs</a><a href="#map">Explore the map</a></nav>
      </div>
    </header>
    <!--archive-start--><section class="jr-archive" id="photographs" aria-labelledby="jr-archive-title">
      <div class="jr-archive-intro"><h2 id="jr-archive-title">The photographs</h2>
      <p>Browse documented water sources, transport and infrastructure. Open any photograph to see the full frame, its source, and the research it helps explain.</p></div>
      <form class="jr-controls" id="jr-filters" hidden>
        <label class="jr-filter">Search photographs<input type="search" name="query" placeholder="Try borehole or Tinda"></label>
        {select('Place', 'place', [r.group for r in records], 'All places')}
        {select('Subject', 'subject', [r.subject for r in records], 'All subjects')}
        {select('Research connection', 'relation', [r.relation for r in records], 'All connections')}
        <button type="reset">Clear filters</button>
      </form>
      <p class="jr-count" id="jr-count" role="status">{len(records)} photographs</p>
      <p class="jr-empty" id="jr-empty" hidden>No photographs match these filters. Choose another place or subject, or clear the filters.</p>
      <nav class="jr-collection-jumps" aria-label="Photographic collections">
        <a href="#sources">At the source</a><a href="#journey">The work of getting water</a><a href="#repair">Building and keeping water working</a>
      </nav>
      <div id="jr-grid">{''.join(sections)}</div>
    </section>
    <!--MAP-->
    <section class="jr-archive jr-reported" aria-labelledby="reported">
      <h2 id="reported">Photographic reporting from the field</h2>
      <p>Open the original reports to see the photographs with their full captions and publication credits.</p>
      <dl>
        <div><dt><a href="https://www.unicef.org/nigeria/stories/enduring-until-nightfall">When a river is the available source</a></dt><dd>Opeyemi Olagunju, UNICEF Nigeria, July 2025. In Nabuken, Adamawa State, the report describes river collection, dry-season shortages and disruptions to school routines.</dd></div>
        <div><dt><a href="https://www.unicef.org/nigeria/stories/back-life">Paying for a repair in Shanga</a></dt><dd>Folashade Adebayo, UNICEF Nigeria, March 2023. The report follows the consequences of a borehole breakdown in Yobe State and efforts to finance the repair.</dd></div>
        <div><dt><a href="https://www.unicef.org/nigeria/stories/pioneering-progress">Mariam Ibrahim, borehole mechanic</a></dt><dd>Folashade Adebayo, UNICEF Nigeria, June 2023. In and around Biu, Borno State, Ibrahim repairs hand pumps and describes a fault that can take a supply out of use.</dd></div>
        <div><dt><a href="https://www.unicef.org/nigeria/stories/getting-clean-water-wheelchair">A water point within reach</a></dt><dd>Oluwatosin Akingbulu, UNICEF Nigeria, July 2018. Reporting from Binginde Share, Kano State, describes accessible water collection and the committee responsible for maintenance.</dd></div>
        <div><dt><a href="https://www.unicef.org/nigeria/stories/displaced-flooding-jigawa">Drinking water after a flood</a></dt><dd>UNICEF Nigeria, 2024. Reporting from Nassarawa, Jigawa State, documents displacement and the distribution of supplies including water purification tablets.</dd></div>
        <div><dt><a href="https://www.unicef.org/nigeria/stories/mitigating-effects-climate-change-water-access-and-quality-nigeria">Water points in places that flood</a></dt><dd>UNICEF Nigeria. The report shows raised collection points in flood-prone communities and solar-powered infrastructure in Ekpo Igbide, Delta State.</dd></div>
      </dl>
    </section><!--archive-end-->'''
    return archive, {
        key: entry(key, record, photos[key], placements.get(key))
        for key, record in RECORDS.items()
    }
