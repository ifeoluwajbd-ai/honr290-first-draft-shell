"""Evidence, action and classroom pages for the River publication."""
from html import escape


def a(target, label):
    return f'<a href="{escape(target, quote=True)}">{escape(label)}</a>'


def chapter(number, label):
    return (f'../documentary/index.html#chapter-{number}', label)


def map_at(query, label):
    return (f'../photo-journal/index.html?{query}#map', label)


def photo(key, label):
    return (f'../photos/{key}/index.html', label)


# Each record's finding is tied to the method, time and place of its source.
STUDIES = [
    dict(key='wada', area='gombe', topics='sources quality', location='Tinda Village, Gombe', year='2021', authors='Wada and colleagues',
         title='What water could people actually reach in Tinda?',
         finding='Wada and colleagues observed a village relying mainly on a dam. Residents also used a river and a well. Laboratory tests detected E. coli in the river and well samples.',
         method='The team observed water collection in Tinda, in Dukku Local Government Area, and tested water samples. Plate 1 in the paper shows the main source, the well and two samples.',
         limit='The results belong to the sources tested during the study. The village coordinates identify Tinda as a community. The researchers did not give a separate coordinate for the well.',
         citation='Wada, Ojima Z., et al. “Dependence of Rural Communities on Unsafe Water Sources – Case Study of Tinda Village, Northeastern Nigeria.” International Journal of Environment and Climate Change, vol. 11, no. 2, 2021, pp. 76–87.',
         url='https://journalijecc.com/index.php/IJECC/article/view/396', doi='10.9734/IJECC/2021/v11i230364', alternate=('https://hal.science/hal-05268312','Author archive'),
         links=[photo('tinda1','View the photographed well'), map_at('place=tinda','Locate Tinda'),chapter(1,'Read The Empty Bucket')]),
    dict(key='aikowe', area='kogi', topics='sources planning', location='Eastern Kogi State', year='2021', authors='Aikowe and Mazancová',
         title='Households in the same area can have different options',
         finding='In Dekina, Ankpa and Omala, the type of source people used varied with characteristics including age, education, ethnic group and occupation. The authors also examined the distance people traveled to collect water.',
         method='The researchers surveyed 404 people and interviewed 12 participants across three local government areas. Interviews and survey answers gave them different ways to understand water-source choices.',
         limit='These are associations in the study. Income was among the characteristics the authors examined. Amina’s decision about spending money is a fictional illustration, and the paper does not establish income as a universal predictor.',
         citation='Aikowe, Jocelyn Ojochide, and Jana Mazancová. “Barriers to Water Access in Rural Communities: Examining the Factors Influencing Water Source Choice.” Water, vol. 13, no. 19, 2021, article 2755.',
         url='https://www.mdpi.com/2073-4441/13/19/2755', doi='10.3390/w13192755',
         links=[map_at('region=eastern-kogi','Explore the three study areas'),chapter(2,'Read The Cost of a Choice')]),
    dict(key='beshiru', area='edo', topics='quality sources', location='Five rivers in Edo North', year='2018', authors='Beshiru and colleagues',
         title='River conditions changed with the season',
         finding='Researchers tested the Osolo, Foreign, Ijoh, Ole and Ole Extension rivers, which served domestic and drinking-water needs. Their combined water-quality measures indicated especially poor conditions in the dry season.',
         method='The authors collected water from three midstream stations per river during wet and dry periods from October 2016 through September 2017. They measured physical and chemical properties and combined them in a water-quality index.',
         limit='The five published coordinates locate the rivers studied. The measurements describe the sampling period. The archive’s photograph of the River Orle near Auchi gives regional context. Its exact relationship to the study sites is unconfirmed.',
         citation='Beshiru, Abeni, et al. “Assessment of Water Quality of Rivers That Serve as Water Sources for Drinking and Domestic Functions in Rural and Pre-Urban Communities in Edo North, Nigeria.” Environmental Monitoring and Assessment, vol. 190, no. 7, 2018, article 387.',
         url='https://link.springer.com/article/10.1007/s10661-018-6771-7', doi='10.1007/s10661-018-6771-7', alternate=('https://pubmed.ncbi.nlm.nih.gov/29886512/','PubMed record'),
         links=[map_at('region=edo-north','Locate the five rivers'),photo('orle','View the regional River Orle photograph'),chapter(1,'Read The Empty Bucket')]),
    dict(key='ordinioha', area='delta', topics='facilities quality', location='Bayelsa and Rivers states', year='2011', authors='B. Ordinioha',
         title='How many water facilities were still working?',
         finding='Of 374 community water facilities in the inventory, 89 were working at the time of the assessment. For residents, having a facility nearby and being able to use it were two different things.',
         method='Ordinioha studied selected rural and semi-urban riverine communities. The study included household questionnaires, field observations, group discussions, a facility inventory and water testing.',
         limit='The paper gives 21 communities in its methods and 22 in the abstract and results. The facility count refers to the sites surveyed. It cannot tell us what share of facilities work across Nigeria today. The map shows the two states containing the sampled communities.',
         citation='Ordinioha, B. “A Survey of the Community Water Supply of Some Rural Riverine Communities in the Niger Delta Region, Nigeria: Health Implications and Literature Search for Suitable Interventions.” Nigerian Medical Journal, vol. 52, no. 1, 2011, pp. 13–18.',
         url='https://pmc.ncbi.nlm.nih.gov/articles/PMC3180744/', alternate=('https://pubmed.ncbi.nlm.nih.gov/21968510/','PubMed record'),
         links=[map_at('region=niger-delta','Explore the study region'),photo('agbere','View Agbere, a regional photograph'),chapter(3,'Read The Borehole That Stopped Working')]),
    dict(key='isukuru', area='national', topics='quality facilities planning', location='Nigeria', year='2024', authors='Isukuru and colleagues',
         title='Who is involved in making a water system last?',
         finding='The authors connect water pollution and shortages to the way infrastructure is built and managed. They recommend cooperation among government agencies, local communities, academic institutions and civil society.',
         method='This review brings together published research on water scarcity, pollution, infrastructure and management in Nigeria.',
         limit='The collaboration described here is a recommendation drawn from the literature. The meeting in Àlàáfíà and the later repair in Amina’s story are imagined scenes.',
         citation='Isukuru, Efe Jeffery, et al. “Nigeria’s Water Crisis: Abundant Water, Polluted Reality.” Cleaner Water, vol. 2, 2024, article 100026.',
         url='https://www.sciencedirect.com/science/article/pii/S2950263224000243', doi='10.1016/j.clwat.2024.100026',
         links=[chapter(4,'Read Who Gets a Say?'),chapter(5,'Read Beyond the First Drop')]),
    dict(key='nwinyi', area='national', topics='quality planning', location='Nigeria', year='2020', authors='Nwinyi and colleagues',
         title='Where does drinking-water evidence come from?',
         finding='This review gathers studies of drinking-water contamination in several Nigerian regions. It discusses how human activities affect local water sources and examines progress toward safe water and sanitation for all.',
         method='The authors compared earlier published studies of drinking-water quality and considered Nigeria’s progress toward Sustainable Development Goal 6.',
         limit='Different studies tested different sources in different years. The review gives national context. Each local result still belongs to the place, source and sampling period of the original study.',
         citation='Nwinyi, Obinna C., et al. “Review of Drinking Water Quality in Nigeria: Towards Attaining the Sustainable Development Goal Six.” Annals of Science and Technology, vol. 5, no. 2, 2020, pp. 58–77.',
         url='https://reference-global.com/article/10.2478/ast-2020-0014', doi='10.2478/ast-2020-0014',
         links=[chapter(1,'Read The Empty Bucket')]),
    dict(key='olagunju', area='adamawa', topics='sources', location='Nabuken, Adamawa State', year='2025', authors='Opeyemi Olagunju',
         title='Water collection in Nabuken, in residents’ own accounts',
         finding='In UNICEF Nigeria’s reporting, residents describe walking to a river to collect water and the difficulty of managing daily routines when that river dries up. Women and girls also describe the lack of private sanitation.',
         method='A reported feature published on 14 July 2025 draws on residents’ accounts in Nabuken, Ganye Local Government Area.',
         limit='Read this as reporting from one community. The original feature hosts its photographs. The reporting names the local government area but gives no village coordinates.',
         citation='Olagunju, Opeyemi. “Enduring until Nightfall.” UNICEF Nigeria, 14 July 2025.',
         url='https://www.unicef.org/nigeria/stories/enduring-until-nightfall',
         links=[map_at('place=nabuken','Locate the reporting area'),chapter(2,'Read The Cost of a Choice')]),
    dict(key='adebayo', area='yobe', topics='facilities planning', location='Shanga, Yobe State', year='2023', authors='Folashade Adebayo',
         title='What happens while a borehole is out of service?',
         finding='UNICEF Nigeria reported that when a main borehole in Shanga stopped working, demand shifted to smaller boreholes. The community head described queues and disruption to household routines. The report follows efforts to finance the repair.',
         method='A March 2023 journalistic account based on local testimony and description of a repair-credit scheme.',
         limit='The report follows one breakdown. It offers a documented comparison for Amina’s fictional episode. The account gives no estimate of how often facilities fail in Yobe.',
         citation='Adebayo, Folashade. “Back to life.” UNICEF Nigeria, 28 March 2023.',
         url='https://www.unicef.org/nigeria/stories/back-life',
         links=[chapter(3,'Read The Borehole That Stopped Working'),('../photo-journal/index.html#reported','Explore original photo reporting')]),
    dict(key='jigawa-flood', area='jigawa', topics='quality sources', location='Nassarawa, Jigawa State', year='2024', authors='UNICEF Nigeria',
         title='What changes when flooding displaces households?',
         finding='UNICEF Nigeria reported that flooding displaced people in Nassarawa, Jigawa State. The response included sanitation and hygiene supplies and water purification tablets at the displacement camp.',
         method='The 27 September 2024 report combines a resident’s account and reporting on the emergency response.',
         limit='The story describes assistance at one camp. It provides neither water-test results nor an estimate for the state as a whole.',
         citation='UNICEF Nigeria. “Displaced by Flooding in Jigawa.” 27 September 2024.',
         url='https://www.unicef.org/nigeria/stories/displaced-flooding-jigawa',
         links=[map_at('place=jigawa-flood','Open the reporting area'),('../photo-journal/index.html#reported','See photo reporting from the field')]),
]


def _record(study):
    source_links = [a(study['url'], 'Read the original ' + ('reporting' if study['key'] in {'olagunju','adebayo','jigawa-flood'} else 'article'))]
    if 'doi' in study:
        source_links.append(a('https://doi.org/'+study['doi'], 'DOI '+study['doi']))
        if study['key'] in {'wada','isukuru'}:
            source_links.append(a('https://api.crossref.org/works/'+study['doi'], 'Crossref citation record'))
    if 'alternate' in study:
        source_links.append(a(*study['alternate']))
    metric = ''
    if study['key']=='ordinioha':
        metric = '<div class="re-meter"><div aria-hidden="true"><i></i></div><p><strong>89 working</strong><span>285 out of service</span></p></div>'
    return f'''<article class="re-record" id="source-{study['key']}" data-area="{study['area']}" data-topics="{study['topics']}">
    <div class="re-byline"><span>{escape(study['authors'])}</span><span>{study['year']}</span></div>
    <div><p class="re-place">{escape(study['location'])}</p><h3>{escape(study['title'])}</h3><p>{escape(study['finding'])}</p>{metric}
    <details><summary>Method, limits and citation</summary><div class="re-methods"><p>{escape(study['method'])}</p><p>{escape(study['limit'])}</p><p class="re-citation">{escape(study['citation'])}</p><div class="re-links">{' '.join(source_links)}</div></div></details>
    <div class="re-links re-related">{''.join(a(*item) for item in study['links'])}</div></div></article>'''


def research():
    groups = [('Field studies',STUDIES[:4]),('Research reviews',STUDIES[4:6]),('Reported perspectives',STUDIES[6:])]
    records=''.join(f'<section class="re-group"><h2 class="section-title">{title}</h2>'+''.join(_record(item) for item in items)+'</section>' for title,items in groups)
    return f'''<div class="re-page page-width"><header class="re-header"><div><p class="kicker">The evidence</p><h1>What makes water accessible?</h1>
    <p class="intro">What could people reach? What did the water tests show? Who could get a broken pump working again? Follow the evidence behind Amina’s story, one place at a time.</p></div>
    <figure id="photo-tinda1"><img src="../images/tinda1.webp" width="706" height="767" alt="An open circular well with a low concrete rim in Tinda Village."><figcaption>Tinda Village, Gombe State. Plate 1B from Wada and colleagues. <a href="../photos/tinda1/index.html">Photograph and credit</a></figcaption></figure></header>
    <section class="evidence-brief" id="access" aria-labelledby="access-title">
    <div><p class="kicker">Research synthesis</p><h2 id="access-title">What would make water usable tomorrow?</h2>
    <p>A water facility counts as infrastructure when it exists. For a household to rely on it, people still need to reach it, afford to use it, and find it working when they arrive.</p></div>
    <dl><div><dt>Can households afford it?</dt><dd>Wada and colleagues reported that packaged borehole water was available in Tinda, though ordinary residents could rarely afford it. <a href="#source-wada">Read the Tinda case study</a></dd></div>
    <div><dt>Can people reach it?</dt><dd>Aikowe and Mazancová studied travel, collection time, source availability, and water quality across three eastern Kogi local government areas. <a href="#source-aikowe">Read the household study</a></dd></div>
    <div><dt>Will it be working?</dt><dd>Of 374 facilities inventoried in selected Niger Delta communities, 89 were working when assessed and 285 were nonfunctional. <a href="#source-ordinioha">Read the facility inventory</a></dd></div>
    <div><dt>Who can act when it fails?</dt><dd>Isukuru and colleagues recommend cooperation among government, residents, researchers, and civil society. Read the review alongside the facility inventory to ask who has the authority, funding, and technical capacity to respond. <a href="#source-isukuru">Read the research review</a></dd></div></dl>
    <p class="brief-scope">The studies cover different places, samples, and periods. The facility inventory describes surveyed sites at the time of assessment.</p>
    </section>
    <form class="re-filters" hidden aria-label="Filter evidence"><label>Place<select name="area"><option value="">All places</option><option value="gombe">Tinda, Gombe</option><option value="kogi">Eastern Kogi</option><option value="edo">Edo North</option><option value="delta">Riverine Niger Delta</option><option value="adamawa">Nabuken, Adamawa</option><option value="yobe">Shanga, Yobe</option><option value="jigawa">Nassarawa, Jigawa</option><option value="national">Nigeria-wide reviews</option></select></label>
    <label>Issue<select name="topic"><option value="">All issues</option><option value="sources">Household access and source choice</option><option value="quality">Water quality</option><option value="facilities">Facility reliability</option><option value="planning">Planning and participation</option></select></label><button type="reset">Clear filters</button><output aria-live="polite">{len(STUDIES)} sources</output></form>
    <p class="re-empty" hidden>No sources match this combination. Choose another place or issue, or clear the filters.</p>{records}
    </div><script defer src="../evidence-assets/filter.js"></script>'''


def action():
    return '''<div class="re-page ea-action page-width"><header class="re-header"><div><p class="kicker">Take Action</p><h1>After the water starts flowing</h1>
    <p class="intro">Bring a photograph and a study to a class, community group, or campus meeting. Start with a practical question about who can respond when a water system breaks.</p><a class="action-primary" href="../classroom/index.html">Open the 25-minute discussion guide</a></div>
    <figure id="photo-commission"><img width="1560" height="1200" src="../images/commission.webp" alt="Residents and organizers gather around a water point with a blue basin."><figcaption>A tap-water project opening in Fudawa/Gondola, Jos, Plateau State. Photograph by Dejazzeez. <a href="../photos/commission/index.html">Photograph and credit</a></figcaption></figure></header>
    <div class="ea-panels"><article><div class="ea-art ea-voice" aria-hidden="true"><span>“</span></div><div class="ea-copy"><p class="re-place">Advocate</p><h2>WaterAid Nigeria</h2><p>WaterAid Nigeria’s advocacy resources explain how to share evidence about water, sanitation and hygiene (WASH), raise awareness, and ask government decision makers about accountability.</p><p>Choose one of its resources to read with your organization. What change does it call for? Who has the authority to act?</p><a href="https://www.wateraid.org/ng/get-involved/become-wash-advocate">Explore WASH Advocacy Opportunities</a></div></article>
    <article><div class="ea-art ea-giving" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="ea-copy"><p class="re-place">Donate &amp; Fundraise</p><h2>Support WaterAid’s Work</h2><p>WaterAid America offers U.S. supporters ways to donate, organize a school fundraising event or create a personal campaign. If you work, you can also check whether your employer matches donations.</p><p>Donations generally support WaterAid’s wider work. These links carry no guarantee of funding a specific Nigerian village or facility.</p><a href="https://www.wateraid.org/us/">Support WaterAid’s Work</a><ul class="ea-link-list"><li><a href="https://www.wateraid.org/us/frequently-asked-questions">Read the supporter FAQ</a></li><li><a href="https://www.wateraid.org/us/plan-your-own-fundraising">Plan a fundraiser</a></li><li><a href="https://www.wateraid.org/us/employer-matched-giving">Explore employer matching</a></li></ul></div></article>
    <article><div class="ea-art ea-campus" aria-hidden="true"><i></i><i></i><i></i></div><div class="ea-copy"><p class="re-place">Take action on campus</p><h2>Take the Conversation to Campus</h2><p>If you’re in Towson’s Student Environmental Organization, Environmental Science and Studies Club, or another campus group, share a chapter at your next meeting. Invite members to plan an awareness discussion or take part in a student-led fundraiser supporting WaterAid.</p><p>Explore existing ways to get involved at Towson. This independent project has no endorsement or partnership from the university or its student organizations.</p><ul class="ea-link-list"><li><a href="https://www.towson.edu/about/sustainability/getinvolved/">Explore Towson Sustainability Opportunities</a></li><li><a href="https://www.towson.edu/social-impact/community-engagement.html">Explore Towson Community Engagement</a></li></ul></div></article></div>
    <section class="ea-discussion"><h2>One question for your next meeting</h2><blockquote>Who should be responsible for keeping a public water facility working after it has been repaired?</blockquote><p>Read the question in Amina’s story, then look at the facility inventory from the Niger Delta. Ask which responsibilities residents could share and which would require funding or technical support.</p><div class="re-links"><a href="../documentary/index.html#chapter-3">Read Chapter 3</a><a href="../research/index.html#source-ordinioha">Read the facility study</a></div></section></div>'''


def classroom():
    return """<div class="page-width classroom"><header class="editorial-intro"><p class="kicker">For educators and reading groups</p>
    <h1>Who keeps the water flowing?</h1><p class="intro">A 25-minute discussion about what happens after a water facility is built.</p></header>
    <ol class="guide-steps"><li><h2>Observe · 5 minutes</h2><p>Look at the <a href="../photos/pump/index.html">hand pump in Irawo</a>. List what you can observe and what you would need to find out before judging whether households can rely on it.</p></li>
    <li><h2>Compare · 10 minutes</h2><p>Read <a href="../documentary/index.html#chapter-3">Amina’s fictional borehole chapter</a> and the <a href="../research/index.html#source-ordinioha">Niger Delta facility inventory</a>. What can each source teach you? Where and when did researchers collect the data?</p></li>
    <li><h2>Draft a maintenance plan · 10 minutes</h2><p>In groups, decide who reports a breakdown, who can authorize a repair, who pays, and how residents would learn when water is available again. List one piece of local evidence you would gather before recommending a plan.</p></li></ol>
    <p><a href="../take-action/index.html">Explore advocacy and education resources</a></p></div>"""
