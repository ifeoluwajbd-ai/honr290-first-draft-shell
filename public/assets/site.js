// The native disclosures work without JavaScript and provide a static map for each place.
const map = document.querySelector('#study-map');

if (map) {
  const places = [...document.querySelectorAll('[data-map]')];
  const showMap = (place) => {
    const source = place.querySelector('.map-fallback');
    map.src = source.src;
    map.alt = source.alt;
    map.hidden = false;
  };

  for (const place of places) {
    place.querySelector('.map-fallback').hidden = true;
    place.addEventListener('toggle', () => {
      if (place.open) {
        showMap(place);
      } else if (!places.some((item) => item.open)) {
        map.hidden = true;
      }
    });
  }

  const initialPlace = places.find((place) => place.open);
  if (initialPlace) showMap(initialPlace);
}

const chapterLinks = document.querySelectorAll('.chapter-nav a');
function markChapter() {
  for (const link of chapterLinks) {
    if (link.hash === location.hash) {
      link.setAttribute('aria-current', 'location');
    } else {
      link.removeAttribute('aria-current');
    }
  }
}
if (chapterLinks.length) {
  markChapter();
  window.addEventListener('hashchange', markChapter);
}
