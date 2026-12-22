'use strict';

const form = document.querySelector('#filters');
const pairs = Array.from(document.querySelectorAll('article'));
const output = document.querySelector('output');
const field = form.elements;
const normalise = text => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/\s+/g,' ').trim();
const catalogue = pairs.map(pair => normalise(
  Array.from(pair.querySelectorAll('header, .images, .notes > p'), el => el.textContent).join(' ')
));

function filter() {
  const kind = field.kind.value;
  const terms = normalise(field.query.value).split(' ');
  let count = 0;
  pairs.forEach((pair, i) => {
    const row = pair.dataset;
    const source = kind === 'depiction' ? row.kind !== 'object' : !kind || row.kind === kind;
    pair.hidden = !(source && (!field.grade.value || row.grade === field.grade.value)
      && (!field.canister.value || row.canister === field.canister.value)
      && terms.every(term => catalogue[i].includes(term)));
    if (!pair.hidden) count++;
  });
  output.textContent = count ? count + ' of ' + pairs.length + ' pairs' : 'No pairs found. Try resetting the filters.';
}

function update() {
  if (location.hash) history.replaceState(null, '', location.href.split('#')[0]);
  const pinned = form.getBoundingClientRect().top <= 1;
  filter();
  if (pinned) window.scrollTo(0, document.querySelector('main').offsetTop - form.offsetHeight);
}
form.oninput = update;
form.onsubmit = event => event.preventDefault();
form.onreset = () => setTimeout(update, 0);
for (const button of document.querySelectorAll('[data-pick]')) {
  button.onclick = () => {
    form.reset();
    field.canister.value = button.dataset.pick;
    document.querySelector('details').open = false;
    update();
    window.scrollTo(0, document.querySelector('main').offsetTop - form.offsetHeight);
    field.canister.focus({preventScroll:true});
  };
}
window.addEventListener('hashchange', () => {
  const target = document.getElementById(location.hash.slice(1));
  if (target?.hidden && pairs.includes(target)) {
    field.kind.value = field.grade.value = field.canister.value = field.query.value = '';
    filter();
    target.scrollIntoView();
  }
});
if (pairs.length) {
  document.querySelectorAll('.js').forEach(el => el.classList.remove('js'));
  filter();
}

// The rectangle belongs to the viewer. The saved page has no overlay.
const dialog = document.querySelector('dialog');
const view = document.querySelector('#view');
const canvas = document.querySelector('#canvas');
const image = canvas.querySelector('img');
const mark = canvas.querySelector('i');
const scale = document.querySelector('#scale');
let actual = false;
function size() {
  if (!dialog.open || !image.naturalWidth) return;
  const fit = Math.min(view.clientWidth / image.naturalWidth, view.clientHeight / image.naturalHeight);
  canvas.style.width = Math.floor(image.naturalWidth * (actual ? 1 : fit)) + 'px';
  scale.textContent = actual ? 'Fit to view' : 'Actual size';
  const focus = mark.hidden ? canvas : mark;
  view.scrollLeft = canvas.offsetLeft + (mark.hidden ? 0 : mark.offsetLeft)
    + focus.offsetWidth/2 - view.clientWidth/2;
  view.scrollTop = canvas.offsetTop - view.offsetTop + (mark.hidden ? 0 : mark.offsetTop)
    + focus.offsetHeight/2 - view.clientHeight/2;
}
image.onload = size;
scale.onclick = () => { actual = !actual; size(); };
window.addEventListener('resize', size);
document.querySelector('#close').onclick = () => dialog.close();
for (const link of document.querySelectorAll('.zoom')) {
  link.onclick = event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || !dialog.showModal) return;
    event.preventDefault();
    actual = false;
    document.querySelector('#name').textContent = image.alt = link.dataset.title;
    document.querySelector('#raw').href = image.src = link.href;
    mark.style.cssText = link.dataset.box;
    mark.hidden = !link.dataset.box;
    dialog.showModal();
    size();
  };
}
