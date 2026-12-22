'use strict';

const catalog = document.querySelector('#catalog');
const reading = document.querySelector('#reading');
const article = reading.querySelector('article');
const source = reading.querySelector('#source');
const input = catalog.querySelector('input');
const output = catalog.querySelector('output');
const list = catalog.querySelector('ul');

// Separate printed signs from the surrounding type, including inline and fenced
// code. Keep adjacent modifiers in one shaping run and leave x₁, y₂ etc. alone.
const shapes = new RegExp(`[${keys.replace('₁₂', '')}][${keys}]*|(?<![\\p{L}\\p{N}])[₁₂]`, 'gu');
function typeset(container) {
  const walker = document.createTreeWalker(container, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  for (const node of nodes) {
    const parts = [];
    let start = 0;
    for (const {index, 0: text} of node.data.matchAll(shapes)) {
      const span = document.createElement('span');
      span.className = 'sign';
      span.textContent = text;
      parts.push(node.data.slice(start, index), span);
      start = index + text.length;
    }
    if (start) node.replaceWith(...parts, node.data.slice(start));
  }
}

function buildIndex() {
  const template = document.createElement('template');
  for (const [path, note] of Object.entries(notes)) {
    template.innerHTML = note.html;
    const body = template.content.textContent;
    note.search = (path + '\n' + body).toLowerCase();
    const sample = (body.match(shapes) || []).sort((a, b) => b.length - a.length)[0] || '';
    const row = document.createElement('li');
    const link = document.createElement('a');
    link.href = '#' + path;
    link.innerHTML = '<div><strong></strong><small></small></div><span class="sign"></span>';
    link.querySelector('strong').textContent = note.title;
    typeset(link.querySelector('strong'));
    link.querySelector('small').textContent = path;
    link.lastElementChild.textContent = sample;
    row.append(link);
    list.append(row);
    note.row = row;
  }
  filter();
}

function filter() {
  const query = input.value.toLowerCase().trim();
  let total = 0;
  for (const note of Object.values(notes)) {
    note.row.hidden = !note.search.includes(query);
    if (!note.row.hidden) total++;
  }
  output.textContent = total + (total === 1 ? ' note' : ' notes');
}

function openNote() {
  const [path, anchor = ''] = location.hash.slice(1).split('#').map(decodeURIComponent);
  const note = Object.hasOwn(notes, path) && notes[path];
  catalog.hidden = !!note;
  reading.hidden = !note;
  document.title = (note ? note.title : 'Research notes') + ' · MS 408';
  if (!note) {
    if (!list.children.length) buildIndex();
    article.replaceChildren();
    return;
  }
  source.textContent = 'Markdown · ' + path;
  source.href = '../../../' + path;
  article.innerHTML = note.html;
  typeset(article);
  const line = /^L(\d+)/.exec(anchor);
  const target = line
    ? [...article.querySelectorAll('[data-line]')].filter(el => +el.dataset.line <= +line[1]).pop()
    : document.getElementById(anchor);
  if (target && article.contains(target)) {
    target.classList.add('location');
    target.scrollIntoView();
  } else window.scrollTo(0, 0);
}

input.addEventListener('input', filter);
window.addEventListener('hashchange', openNote);
openNote();
