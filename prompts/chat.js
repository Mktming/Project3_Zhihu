(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const field = byId('find'), output = byId('count');
  const prev = byId('prev'), next = byId('next'), jump = byId('jump');
  const topics = byId('topics'), anchors = [...topics.querySelectorAll('a')];
  const sections = anchors.map(a => byId(a.hash.slice(1)));
  let active = -1, reading = false;
  function syncTopic() {
    reading = false;
    const edge = byId('tools').offsetHeight + 40;
    let pos = 0;
    for (let i = 1; i < sections.length && sections[i].getBoundingClientRect().top <= edge; i++) pos = i;
    if (pos === active) return;
    if (active >= 0) anchors[active].removeAttribute('aria-current');
    active = pos;
    const link = anchors[pos];
    link.setAttribute('aria-current', 'location');
    if (document.activeElement !== jump) jump.value = link.hash.slice(1);
    const top = link.offsetTop, bottom = top + link.offsetHeight;
    if (bottom > topics.scrollTop + topics.clientHeight) topics.scrollTop = bottom - topics.clientHeight + 6;
    else if (top < topics.scrollTop) topics.scrollTop = Math.max(0,top-32);
  }
  function scheduleTopic() {
    if (!reading) {
      reading = true;
      requestAnimationFrame(syncTopic);
    }
  }
  window.addEventListener('scroll',scheduleTopic,{passive:true});
  window.addEventListener('resize',scheduleTopic);
  window.addEventListener('pageshow',scheduleTopic);
  jump.addEventListener('change', () => {
    if (jump.value) location.hash = jump.value;
  });
  syncTopic();

  let results = [], selected = -1, timer = 0, keyword = '';
  function selectResult(step) {
    if (!results.length) return;
    if (selected !== -1) results[selected].forEach(mark => mark.classList.remove('current'));
    selected = (selected + step + results.length) % results.length;
    const current = results[selected];
    current.forEach(mark => mark.classList.add('current'));
    output.textContent = (selected+1) + ' / ' + results.length;
    current[0].scrollIntoView({block:'center',inline:'center'});
  }
  function clearHighlights() {
    const affected = new Set();
    for (const group of results) for (const mark of group) {
      affected.add(mark.parentNode);
      mark.replaceWith(document.createTextNode(mark.textContent));
    }
    affected.forEach(p=>p.normalize());
    selected = -1;
    results = [];
  }
  // Index each paragraph or cell independently, including text split across inline links and emphasis.
  function highlight(container, pattern) {
    const walk = document.createTreeWalker(container, NodeFilter.SHOW_TEXT);
    const pieces = [];
    let node, text = '';
    while ((node = walk.nextNode())) {
      if (!node.data || node.parentElement.closest('p,li,th,td') !== container) continue;
      pieces.push({node,start:text.length,ranges:[]});
      text += node.data;
    }
    let cursor = 0;
    for (const match of text.matchAll(pattern)) {
      const start = match.index, end = start + match[0].length;
      while (cursor < pieces.length && pieces[cursor].start + pieces[cursor].node.length <= start) cursor++;
      const group = [];
      for (let i = cursor; i < pieces.length && pieces[i].start < end; i++) {
        const piece = pieces[i];
        piece.ranges.push({from:Math.max(0,start-piece.start), to:Math.min(piece.node.length,end-piece.start),group});
      }
      results.push(group);
    }
    for (const {node,ranges} of pieces) {
      if (!ranges.length) continue;
      const fragment = document.createDocumentFragment();
      let last = 0;
      for (const {from,to,group} of ranges) {
        const mark = document.createElement('mark');
        mark.textContent = node.data.slice(from,to);
        fragment.append(node.data.slice(last,from),mark);
        group.push(mark);
        last = to;
      }
      fragment.append(node.data.slice(last));
      node.replaceWith(fragment);
    }
  }
  function search() {
    clearTimeout(timer);
    keyword = field.value.trim();
    clearHighlights();
    if (keyword) {
      const pattern = new RegExp(keyword.replace(/[.*+?^$()|[\]{}\\]/g,'\\$&'),'giu');
      document.querySelectorAll('#transcript :is(p,li,th,td)').forEach(el => highlight(el,pattern));
    }
    prev.disabled = next.disabled = results.length < 2;
    output.textContent = keyword ? '无匹配' : '';
    selectResult(1);
  }
  function scheduleSearch(e) {
    clearTimeout(timer);
    if (e && e.isComposing) return;
    timer = setTimeout(search, 220);
  }
  field.addEventListener('input',scheduleSearch);
  field.addEventListener('compositionend',scheduleSearch);
  field.addEventListener('keydown', e => {
    if (e.isComposing) return;
    if (e.key === 'Enter') {
      e.preventDefault();
      clearTimeout(timer);
      if (keyword !== field.value.trim()) search();
      else selectResult(e.shiftKey ? -1 : 1);
    } else if (e.key === 'Escape') {
      field.value = '';
      search();
    }
  });
  prev.addEventListener('click',()=>selectResult(-1));
  next.addEventListener('click',()=>selectResult(1));
})();
