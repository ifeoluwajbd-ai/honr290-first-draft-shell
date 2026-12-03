const escapeHtml = value => String(value).replace(/[&<>"']/g, character => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'})[character]);
const link = (url, label) => `<a href="${escapeHtml(url)}">${escapeHtml(label)}</a>`;
const fiction = 'Amina and Àlàáfíà Village are fictional. The story draws on research from different Nigerian communities.';
const figuresUsed = new Set();

const pullLines = new Set([
  'The water can’t.', 'Because water can cost time too.',
  'And now, here we were again.', 'But I knew what living without reliable water was like.',
  'We needed safe water to become a real option.'
]);
const highlights = [
  ['Finding water is only the first step','In Tinda Village, researchers documented reliance on a river, a dam, and an unsanitary well. Packaged borehole water was available, but many residents could not afford it.','wada'],
  ['Distance and waiting matter','A Kogi State study examined water-source choice through surveys with 404 people and interviews with 12 participants. It looked at distance, time, water availability, and quality.','aikowe'],
  ['89 of 374 facilities were working','Ordinioha found 285 facilities nonfunctional at the time of inspection in the surveyed Niger Delta communities.','ordinioha'],
  ['Planning takes coordination','Isukuru and colleagues identify a role for government agencies, local communities, academic institutions, and civil society in addressing water challenges.','isukuru'],
  ['A water source also needs to be safe','Testing of five rivers used for household water in Edo North found very poor or unsuitable overall water quality, especially in the dry season.','beshiru'],
];
function paragraphs(lines) {
  return lines.map(line => {
    const dialogue = /^([^:]+): (“.+)$/.exec(line);
    return dialogue
      ? `<p class="dialogue"><strong>${escapeHtml(dialogue[1])}</strong> ${escapeHtml(dialogue[2])}</p>`
      : pullLines.has(line) ? `<p class="pull">${escapeHtml(line)}</p>` : `<p>${escapeHtml(line)}</p>`;
  }).join('');
}
function figure(key, style = 'wide') {
  if (!photos[key] || figuresUsed.has(key)) return '';
  figuresUsed.add(key);
  const p = photos[key];
  return `<figure class="photo ${style}" id="photo-${key}"><img src="${p.src}" alt="${escapeHtml(p.alt)}" width="${p.width}" height="${p.height}" ${style === 'hero-photo' ? 'fetchpriority="high"' : 'loading="lazy"'} decoding="async"><figcaption>${escapeHtml(p.context)} <span class="credit">${escapeHtml(p.author)} / ${link(p.source,p.provider || 'Wikimedia Commons')} · ${link(p.licenseUrl,p.license)}.</span></figcaption></figure>`;
}
function photoPair(first, second) {
  return '<div class="photo-pair measure-wide">' + figure(first, 'paired') + figure(second, 'paired') + '</div>';
}
function reflection(question) {
  return question ? `<aside class="reflection"><p class="eyebrow">Pause and reflect</p><p>${escapeHtml(question)}</p></aside>` : '';
}
function researchCard(index) {
  const [title, body] = cards[index];
  const inventory = index === 2 ? '<figure class="inventory"><figcaption>374 water facilities examined in the Niger Delta study</figcaption><div class="inventory-bar" aria-hidden="true"><span></span><span></span></div><p><strong>89 functional</strong> · <strong>285 nonfunctional</strong> at the time of assessment</p></figure>' : '';
  const [headline, lead, source] = highlights[index];
  return `<section class="measure-wide evidence-wrap"><div class="finding"><p class="eyebrow">What the research found</p><h3>${headline}</h3><p>${lead}</p>${inventory}<p class="finding-source">${link('#source-' + source,references[source].short)}</p></div><p class="eyebrow">Behind the Story</p><details class="evidence"><summary>${escapeHtml(title)}</summary><div><p>${escapeHtml(body)}</p><ul>${cardSources[index].map(key => '<li>' + link('#source-' + key,references[key].short) + '</li>') .join('')}</ul></div></details></section>`;
}
const comparisonLayouts = ['sources-compare','cost-map','repair-flow','perspectives','systems'];
const lenses = [
  ['Distance & risk','Time & money','Shared supply'],
  ['Income & food preparation','Time, work & rest','Household responsibilities'],
  ['External response','Repair funds','Diagnosis & support'],
  ['Households beyond the farms','People missing from the meeting','Committee & technician'],
  ['Accountability','Community involvement','Long-term funding'],
];
function comparison(index, branches) {
  const chapter = editorial[index];
  const number = index + 1;
  const alternatives = branches.map((branch, position) => {
    const [label, gain, cost] = chapter.options[position];
    const inStory = branch.id === chapter.route;
    const recap = index === 0 ? chapters[1].find(scene => scene.recap).recap[branch.id] : [];
    const outcome = inStory
      ? `<p>Read the narrated outcome in ${link('#chapter-' + number + '-path','Amina’s story above')}.</p>`
      : `<div class="voice">${paragraphs(branch.text)}</div>${recap.length ? `<h4>Later that morning</h4><div class="voice">${paragraphs(recap)}</div>` : ''}`;
    return `<li class="comparison-item"><p class="eyebrow">${lenses[index][position]}</p>
      <h4>${escapeHtml(label)}</h4><p class="status">${inStory ? 'Amina’s path' : 'Alternative possibility'}</p>
      <p class="gain">${escapeHtml(gain)}</p><p class="consequence">${escapeHtml(cost)}</p>
      <details class="option"><summary aria-label="Read the full outcome: ${escapeHtml(label)}">Read the full outcome</summary><div class="option-body">${outcome}${reflection(branch.reflection)}</div></details></li>`;
  });
  let context = '';
  if (index === 1) context = '<p class="diagram-start">Water runs low</p><p class="education-note"><strong>School is part of the morning, too.</strong> In Chapter 1, Tunde needs water to get ready while Amina’s mother prepares food for customers.</p>';
  if (index === 2) context = '<ol class="repair-timeline"><li><details><summary>01 · A repair restores access</summary><p>Water closer to home gives Amina more time for work and other responsibilities.</p></details></li><li><details><summary>02 · The pump stops again</summary><p>People leave without filling their containers, and households still need water.</p></details></li><li><details><summary>03 · The village needs a response</summary><p>Residents consider who has the information, money, and expertise to act.</p></details></li></ol>';
  if (index === 4) context = '<p class="diagram-start">Maintenance connects all three</p>';
  return `<section class="comparison measure-wide ${comparisonLayouts[index]}"><h3>${escapeHtml(chapter.comparison)}</h3>${context}<ul class="option-grid">${alternatives.join('')}</ul></section>`;
}
function story(index, scenes) {
  const chapter = editorial[index];
  const number = index+1;
  const branches = scenes.filter(scene => scene.id);
  const path = branches.find(branch => branch.id === chapter.route);
  const voice = scene => `<section class="measure scene"><h3>${escapeHtml(scene.title)}</h3><div class="voice">${paragraphs(scene.text)}</div></section>`;
  const contents = scenes.filter(scene => !scene.id).map(scene => {
    if (scene.recap) return voice({...scene,title:'What Happened Earlier?',text:scene.recap.river});
    if (scene.title === 'Behind the Story') return researchCard(index) + (scene.reflection ? '<div class="measure">' + reflection(scene.reflection) + '</div>' : '');
    if (scene.title === 'One Last Question') return `<section class="measure final-scene"><h3>${escapeHtml(scene.title)}</h3><div class="voice">${paragraphs(scene.text)}</div>${reflection(scene.prompt)}<ul class="reflection-lenses"><li>Building more water facilities.</li><li>Making water affordable and accessible.</li><li>Ensuring facilities are properly maintained.</li><li>Including communities in decisions.</li><li>Combining all of these efforts.</li></ul><p>There is no single solution that works for every community.</p><p>Building infrastructure matters, but so do affordability, location, water safety, maintenance, community knowledge, and continued support.</p></section>`;
    let media = scene.title === chapter.featureAfter ? figure(chapter.feature, chapter.feature === 'collection' ? 'inset' : 'wide') : '';
    if (index === 0 && scene.title === 'An Ordinary Morning') media = figure('bucket','inset');
    if (index === 0 && scene.title === 'The Decision') media = figure('riverFetch','inset');
    if (index === 1 && scene.title === 'What Does Water Really Cost?') media = photoPair('walk','gombe');
    if (scene.title === 'Not Again') media = figure('broken','inset');
    if (scene.title === 'The River') media = figure('riverEnd');
    const chosen = scene.prompt ? `<section class="measure scene" id="chapter-${number}-path"><p class="eyebrow">Amina’s path</p><h3>${escapeHtml(path.title)}</h3><div class="voice">${paragraphs(path.text)}</div></section>${comparison(index, branches)}` : '';
    const split = media && ['An Ordinary Morning','The Morning Continues','Not Again','The Community Meeting','Something Finally Changed'].includes(scene.title);
    if (scene.title === 'The River') return media + voice(scene);
    return (split ? `<div class="scene-spread measure-wide">${media}${voice(scene)}</div>` : voice(scene) + media) + chosen;
  }).join('');
  return `<section class="chapter" id="chapter-${number}" aria-labelledby="title-${number}"><header class="chapter-head measure-wide"><p class="eyebrow">Chapter 0${number} / 05 <span>·</span> ${escapeHtml(chapter.time)}</p><h2 id="title-${number}">${escapeHtml(chapter.title)}</h2><p class="dek">${escapeHtml(chapter.description)}</p><p class="fiction">Àlàáfíà Village, Nigeria · Amina, ${number === 5 ? '26' : '24'} · Fictional narrative</p></header>${contents}</section>`;
}
function indexPanel() {
  return `<section class="timeline measure-wide" id="chapters" aria-labelledby="timeline-title"><p class="eyebrow">Follow the story</p><h2 id="timeline-title">Five chapters in Àlàáfíà</h2><ol>${chronology.map(([time,event,number]) => `<li><a href="#chapter-${number}"><span class="eyebrow">${escapeHtml(time)}</span><strong>${escapeHtml(editorial[number-1].title)}</strong><span>${escapeHtml(event)}</span></a></li>`).join('')}</ol></section>`;
}
function sourceList() {
  return `<section class="reference measure-wide" id="research"><p class="eyebrow">Evidence and context</p><h2>Research &amp; Sources</h2><p><a href="../research/index.html">Explore Research &amp; Evidence</a></p><p>${fiction} The improved system in Chapter 5 is an imagined example. Local studies describe particular communities and study samples, including Ordinioha’s inventory of 374 facilities.</p><ol>${Object.entries(references).map(([key,r]) => `<li id="source-${key}"><p>${escapeHtml(r.author)}${r.author.endsWith('.') ? '' : '.'} “${escapeHtml(r.title)}.” <cite>${escapeHtml(r.journal)}</cite>, ${escapeHtml(r.issue)}. ${link(r.url,'Original source')}${r.alternate ? ' · ' + link(r.alternate,'Alternate source record') : ''}</p><p class="scope">${escapeHtml(r.scope)}</p></li>`).join('')}</ol></section>`;
}
function credits() {
  return `<section class="reference measure-wide" id="credits"><p class="eyebrow">Documentary photographs</p><h2>Photo credits</h2><p><a href="../photo-journal/index.html">Visit the Photo Journal</a></p><p>The photographs show real places, objects, and people in their documented contexts. The village, its residents, and the events in the narration are fictional.</p><ul>${[...figuresUsed].map(key => { const p=photos[key]; return `<li><p>${link(p.source,p.title)} by ${escapeHtml(p.author)}. ${escapeHtml(p.provider || "Wikimedia Commons")}. ${link(p.licenseUrl,p.license)}.</p><p class="scope">${escapeHtml(p.context)} ${escapeHtml(p.changes)}</p></li>`; }).join('')}</ul></section>`;
}
const opening = `<section class="opening" id="opening"><div class="opening-copy"><p class="eyebrow">Rural Nigeria · A photographic documentary</p><h1>When the River Is the <em>Only Choice</em></h1><p class="dek">What would you do if safe water wasn’t an option?</p><a class="start" href="#chapter-1">Read Amina’s story ↓</a><p class="fiction">${fiction}</p></div>${figure('river','hero-photo')}</section>`;
const beyond = `<section class="take-action measure-wide" id="take-action" aria-labelledby="action-title">
<div class="action-intro"><p class="eyebrow">Put what you’ve learned to work</p><h2 id="action-title">Beyond Awareness: Take Action</h2>
<p>Learning about water insecurity is a starting point. You can share what you’ve learned and support people and organizations already working toward lasting access.</p>
<p>If you’re part of Towson’s Student Environmental Organization, Environmental Science and Studies Club, or another campus group, start with the people around you. You can contribute from campus through a discussion, shared resources, or a fundraiser.</p></div>
<ol class="action-path" aria-label="From understanding to participation"><li>Understand the issue</li><li>Share what you’ve learned</li><li>Support existing initiatives</li><li>Encourage wider participation</li></ol>
<div class="action-cards">
<article class="action-card"><div class="action-visual" aria-hidden="true"><span>Speak up</span><div class="advocacy-symbol">“ ”</div></div><div class="action-copy"><p class="eyebrow">Advocate</p><h3>WaterAid Nigeria</h3><p>Explore WaterAid Nigeria’s work on water, sanitation, and hygiene (WASH). Its advocacy resources suggest ways to share evidence, raise awareness, and encourage government accountability.</p><p class="next-step"><strong>Start here</strong> Find one resource you can discuss or share with your organization.</p><a class="action-link" href="https://www.wateraid.org/ng/get-involved/become-wash-advocate">Explore WASH Advocacy Opportunities</a></div></article>
<article class="action-card"><div class="action-visual support-visual" aria-hidden="true"><span>Pool your support</span><div class="support-symbol"><i></i><i></i><i></i></div></div><div class="action-copy"><p class="eyebrow">Donate &amp; Fundraise</p><h3>Support WaterAid’s Work</h3><p>WaterAid America offers U.S. supporters ways to contribute to its wider water, sanitation, and hygiene work.</p><ul><li>Make a donation.</li><li>Organize a school fundraising event.</li><li>Create a personal fundraising campaign.</li><li>Check whether your employer offers matching gifts.</li></ul><p class="next-step"><strong>Start here</strong> Read the supporter information and choose an option that fits your time and means.</p><a class="action-link" href="https://www.wateraid.org/us/">Support WaterAid’s Work</a><div class="support-links"><a href="https://www.wateraid.org/us/frequently-asked-questions">Supporter information</a><a href="https://www.wateraid.org/us/plan-your-own-fundraising">Plan a fundraiser</a><a href="https://www.wateraid.org/us/employer-matched-giving">Explore employer matching</a></div><p class="action-note">Donations support WaterAid’s wider work. A gift through these links is not a commitment to fund a particular Nigerian village or project.</p></div></article>
<article class="action-card"><div class="action-visual campus-visual" aria-hidden="true"><span>Bring people together</span><div class="campus-symbol">○ ○ ○</div></div><div class="action-copy"><p class="eyebrow">Take Action on Campus</p><h3>Take the Conversation to Campus</h3><p>Share this documentary with your student organization. Propose a discussion about water inequality, or organize or join an awareness event and fundraiser supporting WaterAid.</p><p class="next-step"><strong>Start here</strong> Bring one question to your next meeting: What could our group do with what we’ve learned?</p><a class="action-link" href="https://www.towson.edu/about/sustainability/getinvolved/">Explore Towson Sustainability Opportunities</a><a class="secondary-action" href="https://www.towson.edu/social-impact/community-engagement.html">Explore Towson Community Engagement</a><p class="action-note">These are suggestions for student-led action. Towson University and its student organizations have not endorsed or partnered with this documentary.</p></div></article>
</div></section>`;
function researchGeography() {
  const mapViews = ["place=tinda", "region=eastern-kogi", "region=edo-north", "region=niger-delta"];
  const places = [
    ['Tinda Village, Gombe State','Northeastern Nigeria · Exact-site photographs','Wada and colleagues locate Tinda in Dukku Local Government Area at approximately 10.7873° N, 10.8907° E. They documented reliance on a river, a dam, and an unsanitary well. Their Plate 1 photographs let readers see the documented sources and the two water samples. Appearance alone cannot establish safety.','wada',['tinda0','tinda1','tinda2','tinda3']],
    ['Dekina, Ankpa, and Omala','Eastern Kogi State · Regional photograph','Aikowe and Mazancová studied water-source decisions in these three local government areas. Their survey examined travel, waiting, source availability, and quality. The photograph shows Lokoja, elsewhere in Kogi.','aikowe',['lokoja']],
    ['Five rivers in Edo North','Edo State · Regional photograph','Beshiru and colleagues sampled the Osolo, Foreign, Ijoh, Ole, and Ole Extension rivers. Their water quality assessment found particularly poor conditions in the dry season. The photograph shows the River Orle at Osihomole; its location is unconfirmed as one of the sampling sites.','beshiru',['orle']],
    ['Riverine communities in Bayelsa and Rivers states','Niger Delta · Regional photograph','Ordinioha inventoried 374 community water facilities and found 89 functional at assessment. Agbere is shown as regional context. Its inclusion in the survey is unconfirmed.','ordinioha',['agbere']],
  ];
  return `<section class="geography" id="study-locations" aria-labelledby="locations-title">
    <div class="measure-wide geo-header"><div><h2 id="locations-title">Where the Research Takes Place</h2><p>${fiction} The overview marks the four study areas. Each photograph records its own location and context.</p><p class="doc-map-link"><a href="../photo-journal/index.html#map">Explore the interactive research map</a></p><ol class="map-key">${places.map(([name],index) => '<li>' + link('#region-' + (index+1),name) + '</li>').join('')}</ol></div><figure class="map-frame">${studyMap}<figcaption>Approximate study areas · Nigeria outline from ${link('https://www.naturalearthdata.com/about/terms-of-use/','Natural Earth (public domain)')}. Markers do not locate individual households or facilities.</figcaption></figure></div>
    <div class="measure-wide place-grid">${places.map(([name,scope,body,ref,keys],index) => `<article class="place" id="region-${index+1}"><p class="eyebrow">${index+1} · ${scope}</p><h3>${name}</h3><p>${body}</p><p class="study-citation">${link('#source-' + ref,references[ref].short)}</p><p class="doc-place-link"><a href="../photo-journal/index.html?${mapViews[index]}#map">Explore this area on the map</a> · ${keys.map((key, i) => link("../photos/" + key + "/index.html", keys.length === 1 ? "View the photograph record" : "Plate 1" + "ABCD"[i])).join(" · ")}</p></article>`).join('')}</div></section>`;
}
const storyContent = chapters.map((scenes,index) => story(index,scenes)).join('');
process.stdout.write(opening + '<!--reader-body-->' + indexPanel() + storyContent + beyond + `<section class="closing"><div class="measure"><p>And a solution should last longer than the day it is celebrated.</p><h2>Safe water should not be a difficult choice.</h2><a href="#research">Explore the research ↓</a></div></section>` + researchGeography() + sourceList() + credits());

