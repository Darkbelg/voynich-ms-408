// Search local records, including original titles and languages in the catalogue.
const search = document.querySelector('#find');
const counter = document.querySelector('#count');
const sections = Array.from(document.querySelectorAll('.cards'));
const tidy = s => s.normalize('NFKD').toLowerCase().replace(/\p{M}/gu,'').replace(/[.\s_’'-]+/g,' ').trim();
const cards = Array.from(document.querySelectorAll('.cards article'), item => ({
    item, text:tidy(item.innerText + ' ' + item.dataset.find)
}));
function filter() {
    const words=tidy(search.value).split(' ');
    let count=0;
    for(const {item,text} of cards) {
        item.hidden=!words.every(w=>text.includes(w));
        if(!item.hidden)count++;
    }
    for (const section of sections) {
        const hide = !section.querySelector('article:not([hidden])');
        section.hidden=hide;
        const heading=section.previousElementSibling;
        heading.hidden=hide;
        document.querySelector('a[href="#'+heading.id+'"]').hidden=hide;
    }
    counter.textContent=count+' of '+cards.length+' manuscripts';
}
search.addEventListener('input',filter);
window.addEventListener('pageshow',filter);
filter();
