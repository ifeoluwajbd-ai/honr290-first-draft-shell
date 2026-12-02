/* Uses the same HTML records for the text directory, filters and map popups. */
(() => {
  'use strict';
  const section = document.getElementById('map');
  if (!section || !section.querySelector('#river-map-canvas')) return;
  const get = selector => section.querySelector(selector);
  const region = get('#river-region'), issue = get('#river-issue');
  const directory = get('#location-list'), mobilePanel = get('#river-mobile-detail');
  const status = get('#river-map-status');
  const records = Array.from(section.querySelectorAll('[data-place]'), el => ({
    id:el.dataset.place, el, region:el.dataset.region, issues:el.dataset.issues.split(' '),
    area:el.dataset.area, kind:el.dataset.kind, position:el.dataset.position?.split(',').map(Number),
    title:el.querySelector('.river-place-name').textContent
  }));
  const find = id => records.find(r => r.id === id);
  const mobile = window.matchMedia('(max-width: 650px)');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const geo = window.RiverAtlas;
  let map, recordsLayer, geographyLayer, labelLayer, layerFor = new Map(), matched = records;
  let selected = null, tileLayer = null, lastOpener = null, popup = null, tileGeneration = 0;
  const shapes = geo && new Map([...geo.states.features, ...geo.areas.features].map(f => [f.properties.name, f]));
  const nigeria = [[4.12,2.63],[13.94,14.69]];
  const availability = new URLSearchParams(location.search);
  if (Array.from(region.options).some(o=>o.value===availability.get('region'))) region.value=availability.get('region');
  if (Array.from(issue.options).some(o=>o.value===availability.get('issue'))) issue.value=availability.get('issue');
  const writeURL=() => {
    try {
      const u = new URL(location.href);
      for (const [key,value] of [['region',region.value],['issue',issue.value],['place',selected?.id]]) {
        if (value) u.searchParams.set(key,value); else u.searchParams.delete(key);
      }
      history.replaceState(history.state,'',u);
    } catch { /* file previews can disallow history updates */ }
  };
  function openDirectory(){
    directory.open = true;
    directory.querySelector('summary').focus({preventScroll:true});
  }
  for (const link of section.querySelectorAll('a[href="#location-list"]')) link.addEventListener('click',openDirectory);
  function showHash(){
    if (location.hash==='#location-list') { directory.open=true; return; }
    const r=find(location.hash.replace('#place-',''));
    if (r && location.hash.startsWith('#place-')) {
      directory.open=true; r.el.querySelector('details').open=true;
      r.el.scrollIntoView({block:'start'});
    }
  }
  window.addEventListener('hashchange',showHash);
  function visibleRecords(){
    matched=records.filter(r=>(!region.value||region.value===r.region)&&(!issue.value||r.issues.includes(issue.value)));
    const ids=new Set(matched.map(r=>r.id));
    for(const r of records) r.el.hidden=!ids.has(r.id);
    const label=matched.length+' location'+(matched.length===1?'':'s');
    get('#river-match').textContent=label+' shown';
    get('.river-directory-count').textContent=label;
    get('#river-no-matches').hidden=!!matched.length;
    if (!matched.length) directory.open=true;
  }
  function showAreaFor(r){
    if(r.position) return L.latLng(r.position);
    return L.geoJSON(shapes.get(r.area)).getBounds();
  }
  function fitResults(){
    if(!map) return;
    if(!matched.length||(!region.value&&!issue.value)){map.fitBounds(nigeria,{padding:[12,12],animate:false});return;}
    if(matched.length===1&&matched[0].position){map.setView(matched[0].position,9,{animate:false});return;}
    const ext=L.latLngBounds([]);
    matched.forEach(r=>ext.extend(showAreaFor(r)));
    map.fitBounds(ext,{maxZoom:10,padding:[26,28],animate:false});
  }
  function textEl(tag,cls,value){
    const n=document.createElement(tag);n.className=cls;n.textContent=value;return n;
  }
  function card(r,compact=false){
    const elem=document.createElement('article');elem.className='river-location-card';
    elem.setAttribute('aria-label', r.title+' location details');
    elem.append(textEl('p','river-region-name',r.el.querySelector('.river-region-name').textContent));
    elem.append(textEl('h3','',r.title));
    elem.append(textEl('p','river-citation',r.el.querySelector('.river-place-precision').textContent));
    const fig=r.el.querySelector('figure');
    if(fig){
      const f=fig.cloneNode(true); f.querySelector('img').loading='eager'; elem.append(f);
    }
    elem.append(r.el.querySelector('.river-place-finding').cloneNode(true));
    elem.append(r.el.querySelector('.river-citation').cloneNode(true));
    elem.append(r.el.querySelector('.river-location-links').cloneNode(true));
    return elem;
  }
  function clearSelection(rememberURL=true){
    selected=null;
    if(map&&popup){map.closePopup(popup); popup=null;}
    mobilePanel.hidden=true;mobilePanel.replaceChildren();
    if(rememberURL)writeURL();
  }
  function closeAndReturn(){
    clearSelection();
    if(lastOpener?.isConnected)lastOpener.focus({preventScroll:true});else map?.getContainer().focus({preventScroll:true});
  }
  function select(r,locate=false,at=null,opener=null){
    if(!map)return;
    clearSelection(false);lastOpener=opener||document.activeElement;selected=r;
    const geometry=showAreaFor(r);
    if(locate){
      if(r.position)map.setView(geometry,9,{animate:false});
      else map.fitBounds(geometry,{padding:[26,26],maxZoom:9,animate:false});
    }
    const center=at|| (r.position?geometry:geometry.getCenter());
    if(mobile.matches){
      const close=textEl('button','river-close-card','Close');close.type='button';
      close.setAttribute('aria-label','Close '+r.title+' details');close.addEventListener('click',closeAndReturn);
      mobilePanel.replaceChildren(close,card(r));mobilePanel.hidden=false;
      mobilePanel.tabIndex=-1;mobilePanel.focus({preventScroll:true});
      if(opener)mobilePanel.scrollIntoView({block:'nearest',behavior:'instant'});
    }else{
      popup=L.popup({maxWidth:310,minWidth:220,autoPanPadding:[16,16],closeOnClick:false,autoClose:true})
        .setLatLng(center).setContent(card(r)).openOn(map);
      const anchor=popup.getElement()?.querySelector('.leaflet-popup-close-button');
      if(anchor){
        anchor.setAttribute('aria-label','Close '+r.title+' details');
        anchor.addEventListener('click', event=>{event.preventDefault();closeAndReturn();},{capture:true,once:true});
        if(opener)anchor.focus({preventScroll:true});
      }
    }
    status.textContent='Showing '+r.title+'.';writeURL();
  }
  function bindArea(layer,r){
    layer.on('add',()=>{
      const node=layer.getElement();
      node.setAttribute('tabindex','0');node.setAttribute('role','button');node.setAttribute('aria-label',r.title+', show study details');
      node.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.stopPropagation();select(r,false,null,node);}});
    });
    layer.on('click',e=>select(r,false,e.latlng,layer.getElement()));
  }
  function makeMarker(p,label,count){
    const icon=L.divIcon({className:'river-point'+(count?' river-cluster':''),html:'<span>'+ (count||'')+'</span>',iconSize:[36,36],iconAnchor:[18,18]});
    return L.marker(p,{icon,keyboard:true,title:label,alt:label,autoPanOnFocus:false,bubblingMouseEvents:false});
  }
  let clusterMode=null;
  function redrawRecords(){
    if(!map)return;
    recordsLayer.clearLayers();layerFor.clear();
    const edo=matched.filter(r=>r.region==='edo-north');
    clusterMode=map.getZoom()<8 && edo.length>1;
    for(const r of matched){
      if(r.position){
        if(clusterMode&&r.region==='edo-north')continue;
        const marker=makeMarker(r.position,r.title+', show study details');
        marker.on('click',()=>select(r,false,null,marker.getElement()));
        marker.addTo(recordsLayer);layerFor.set(r.id,marker);
      }else{
        const report=r.kind==='report';
        const polygon=L.geoJSON(shapes.get(r.area),{
          style:{color:report?'#67597b':'#8b4e2c',weight:2.15,fillColor:report?'#9487aa':'#c48952',fillOpacity:.36,dashArray:report?'5 4':null},
          onEachFeature:(_,layer)=>bindArea(layer,r)
        }).addTo(recordsLayer);layerFor.set(r.id,polygon);
      }
    }
    if(clusterMode){
      const bounds=L.latLngBounds(edo.map(r=>r.position));
      const cluster=makeMarker(bounds.getCenter(),edo.length+' Edo North river sites. Zoom to view individual sites.',edo.length);
      cluster.on('click',()=>{
        map.fitBounds(bounds,{padding:[42,42],maxZoom:11,animate:false});
        if(map.getZoom()<8)map.setZoom(8);
        layerFor.get(edo[0].id)?.getElement()?.focus({preventScroll:true});
        status.textContent='Zoomed to the five Edo North river sites.';
      });
      cluster.addTo(recordsLayer);
    }
  }
  function paintLabels(){
    if(!map||!labelLayer)return;
    labelLayer.clearLayers();
    if(tileLayer)return;
    const z=map.getZoom();
    const labels=geo.states.features.filter(f=>z>=7||['Gombe','Kogi','Edo','Rivers','Bayelsa','Adamawa','Niger','Borno','Sokoto','Oyo','Kano'].includes(f.properties.name));
    for(const f of labels){
      if(z<5)continue;
      if(z<7&&['Rivers','Bayelsa'].includes(f.properties.name))continue;
      const p=L.geoJSON(f).getBounds().getCenter();
      const text=textEl('span','',f.properties.name);
      const icon=L.divIcon({className:'river-atlas-label',html:text,iconSize:[54,14],iconAnchor:[-3,0]});
      L.marker(p,{icon,interactive:false,keyboard:false,pane:'shadowPane'}).addTo(labelLayer);
    }
  }
  function useLocalTiles(msg){
    tileGeneration++;
    if(tileLayer){map.removeLayer(tileLayer);tileLayer=null;}
    if(!map.hasLayer(geographyLayer))geographyLayer.addTo(map);
    get('#river-tiles').setAttribute('aria-pressed','false');
    get('#river-tiles').textContent='Show street map';
    paintLabels();status.textContent=msg;
  }
  function useStreetTiles(){
    if(tileLayer){useLocalTiles('Offline study map is visible.');return;}
    if(!/^https?:$/.test(location.protocol)){
      status.textContent='The street layer needs an online website address. All study locations, boundaries and filters work in this offline copy.';return;
    }
    const api=window.RiverMapSettings?.geoapifyKey||'';
    const url=api?'https://maps.geoapify.com/v1/tile/osm-bright/{z}/{x}/{y}.png?apiKey='+encodeURIComponent(api):'https://tile.openstreetmap.org/{z}/{x}/{y}.png';
    const attr='<a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors</a>'+ (api?' · <a href="https://www.geoapify.com/">Powered by Geoapify</a> · <a href="https://openmaptiles.org/">© OpenMapTiles</a>':'');
    const generation=++tileGeneration;let loaded=0,failed=0;
    tileLayer=L.tileLayer(url,{attribution:attr,maxZoom:14,referrerPolicy:'strict-origin-when-cross-origin',updateWhenIdle:true,keepBuffer:1});
    tileLayer.on('tileload',()=>{
      if(generation!==tileGeneration)return;
      loaded++;
      if(loaded===1){map.removeLayer(geographyLayer);paintLabels();status.textContent='The street map is visible.';}
    });
    tileLayer.on('tileerror',()=>{failed++;});
    tileLayer.on('load',()=>{if(generation===tileGeneration&&failed&&!loaded)useLocalTiles('Street tiles are unavailable. The offline study map is visible.');});
    tileLayer.addTo(map);get('#river-tiles').textContent='Use offline study map';get('#river-tiles').setAttribute('aria-pressed','true');status.textContent='Loading street map…';
  }
  function initialize(){
    get('.river-atlas-interactive').hidden=false;
    map=L.map('river-map-canvas',{scrollWheelZoom:false,dragging:!L.Browser.mobile,tapHold:false,keyboard:true,minZoom:4,maxZoom:14,
      maxBounds:[[-2,-9],[23,25]],maxBoundsViscosity:.85,zoomAnimation:!reduced,fadeAnimation:!reduced,markerZoomAnimation:!reduced});
    map.createPane('atlasGround');map.getPane('atlasGround').style.zIndex=210;map.getPane('atlasGround').style.pointerEvents='none';
    const opts=(style)=>({pane:'atlasGround',interactive:false,style});
    geographyLayer=L.layerGroup([
      L.geoJSON(geo.countries,opts({color:'#99a89c',weight:1,fillColor:'#e8e7dc',fillOpacity:1})),
      L.geoJSON(geo.states,opts({color:'#a1b1a0',weight:.8,fillColor:'#ebefdd',fillOpacity:1})),
      L.geoJSON(geo.rivers,opts({color:'#75a7b1',weight:1.4,opacity:.9,fill:false}))
    ]).addTo(map);
    map.attributionControl.setPrefix('<a href="https://leafletjs.com/">Leaflet</a>');
    map.attributionControl.addAttribution('<a href="https://www.geoboundaries.org/">geoBoundaries/GRID3</a> · <a href="https://www.naturalearthdata.com/">Natural Earth</a>');
    recordsLayer=L.layerGroup().addTo(map);labelLayer=L.layerGroup().addTo(map);
    fitResults();redrawRecords();paintLabels();
    map.on('zoomend',()=>{
      const redo=map.getZoom()<8&&matched.filter(x=>x.region==='edo-north').length>1;
      if(redo!==clusterMode)redrawRecords();paintLabels();
    });
    map.on('popupclose',e=>{if(e.popup===popup){popup=null;selected=null;writeURL();}});
    get('#river-home').addEventListener('click',()=>{clearSelection();map.fitBounds(nigeria,{padding:[12,12],animate:false});status.textContent='Viewing Nigeria.';});
    get('#river-tiles').addEventListener('click',useStreetTiles);
    if(window.RiverMapSettings?.geoapifyKey){
      get('#river-tile-note').innerHTML='The study map works offline. Opening the optional street map sends map requests to Geoapify, including your IP address. <a href="https://www.geoapify.com/privacy-policy/">Map provider privacy</a>.';
    }else if(!/^https?:$/.test(location.protocol)){
      get('#river-tiles').hidden=true;
      get('#river-tile-note').textContent='The offline study map includes all published locations. Street detail is available in the online edition.';
    }
    const pan={north:[0,-140],south:[0,140],west:[-140,0],east:[140,0]};
    for(const b of section.querySelectorAll('[data-pan]'))b.addEventListener('click',()=>map.panBy(pan[b.dataset.pan],{animate:false}));
    for(const r of records){
      const b=r.el.querySelector('.river-show-place');b.hidden=false;b.addEventListener('click',()=>{get('#river-map-canvas').scrollIntoView({block:'center',behavior:'instant'});select(r,true,null,b);});
    }
    section.addEventListener('keydown',e=>{if(e.key==='Escape'&&selected){e.preventDefault();closeAndReturn();}});
    if('ResizeObserver' in window)new ResizeObserver(()=>map.invalidateSize({pan:false})).observe(map.getContainer());
  }
  visibleRecords();
  get('.river-filters').hidden=false;
  function changeFilters(){
    clearSelection(false);visibleRecords();redrawRecords();fitResults();writeURL();
  }
  region.addEventListener('change',changeFilters);issue.addEventListener('change',changeFilters);
  get('#river-clear').addEventListener('click',()=>{region.value='';issue.value='';changeFilters();});
  if(window.L&&geo)initialize();
  else{directory.open=true;get('.river-atlas-intro').append(' Map graphics are unavailable. All locations and evidence are listed below.');}
  const start=find(availability.get('place'));
  if(start&&matched.includes(start)){
    if(map)select(start,true);else{directory.open=true;start.el.querySelector('details').open=true;}
  }
  showHash();
})();
