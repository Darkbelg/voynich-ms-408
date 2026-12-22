'use strict';
// Hash = one-based published view / optional Yale scan, or grid / optional scan.
const byId = id => document.getElementById(id);
const pages = Array.from(document.querySelectorAll('#grid a'));
const selector = byId('page');
const yale = byId('yale');
const position = byId('position');
const n = pages.length;
let page = 1;
let grid = false;
function parse(hash) {
    const [p, scan] = hash.replace(/^#/, '').split('/');
    const valid = (x, last) => /^\d+$/.test(x) && Number(x) >= 1 && Number(x) <= last;
    return {
        grid: p === 'grid',
        view: valid(p, n) ? Number(p) : 1,
        scan: valid(scan, yale.options.length - 1) ? Number(scan) : 0
    };
}
function go(p, scan = yale.selectedIndex) {
    if (p !== 'grid' && !(p >= 1 && p <= n)) return;
    location.hash = '#' + p + (scan ? '/' + scan : '');
}
function display() {
    const state = parse(location.hash);
    grid = state.grid;
    if (!grid) page = state.view;
    const scan = state.scan;
    yale.selectedIndex = scan;
    selector.selectedIndex = page - 1;
    position.value = page;
    byId('prev').disabled = page === 1;
    byId('next').disabled = page === n;
    byId('toolbar').hidden = grid;
    byId('grid').hidden = !grid;
    byId('reader').hidden = grid;
    byId('intro').hidden = !grid;
    byId('mode').textContent = grid ? 'Return to page' : 'All views';
    if (grid) {
        window.scrollTo(0,0);
        if (page > 1) pages[page-1].scrollIntoView({block:'center'});
        return;
    }
    const a = pages[page - 1];
    const label = selector.options[page - 1].textContent;
    byId('scan').src = a.href;
    byId('scan').alt = label;
    byId('full').href = a.href;
    byId('label').textContent = label;
    byId('source').href = a.dataset.source;
    byId('cite').textContent = a.dataset.pdf ? 'Open PDF here' : 'Open JPEG';
    byId('cite').href = a.dataset.pdf || a.href;
    byId('yale-view').hidden = !scan;
    if (scan) {
        const path = '../../parallel/plates/' + String(scan).padStart(3,'0') + '.jpg';
        const tag = 'MS 408 · ' + yale.options[scan].textContent;
        byId('other').src = path;
        byId('other').alt = tag;
        byId('other-label').textContent = tag;
        byId('other-full').href = path;
        byId('visual').href = '../../parallel/index.html#' + scan;
        byId('yale-source').href = yale.options[scan].dataset.url;
    }
    window.scrollTo(0,0);
}
pages.forEach((a,i) => a.addEventListener('click', e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.button !== 0) return;
    e.preventDefault();
    go(i + 1);
}));
byId('mode').onclick = () => go(grid ? page : 'grid');
byId('prev').onclick = () => go(page - 1);
byId('next').onclick = () => go(page + 1);
selector.onchange = () => go(selector.selectedIndex + 1);
position.onchange = () => {
    if (position.checkValidity()) go(Number(position.value));
    else position.value = page;
};
position.onkeydown = e => { if (e.key === 'Enter') position.blur(); };
yale.onchange = () => go(page);
window.addEventListener('hashchange',display);
window.addEventListener('keydown', e => {
    if (grid || e.altKey || e.metaKey || e.ctrlKey || /^(INPUT|SELECT)$/.test(e.target.tagName)) return;
    if (e.key === 'ArrowLeft') go(page - 1);
    if (e.key === 'ArrowRight') go(page + 1);
});
byId('mode').hidden = false;
display();
