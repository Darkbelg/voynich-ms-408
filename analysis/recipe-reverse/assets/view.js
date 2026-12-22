'use strict';
const modal=document.querySelector('dialog');
document.querySelector('#close').onclick=()=>modal.close();
document.querySelectorAll('.picture').forEach(link=>{
  link.onclick=event=>{
    if(!modal.showModal||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey) return;
    event.preventDefault();
    document.querySelector('#label').textContent=link.dataset.caption;
    document.querySelector('#raw').href=modal.querySelector('img').src=link.href;
    modal.querySelector('img').alt=link.firstElementChild.alt;
    modal.showModal();
  };
});
