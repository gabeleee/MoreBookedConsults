// Shared behaviour for the guide pages (not the homepage).
(function(){
  // 1. Intro and match links carry what the owner picked to the homepage form
  document.querySelectorAll('a[data-need]').forEach(function(a){
    var p=a.getAttribute('href').split('#');
    a.setAttribute('href',p[0]+'?need='+encodeURIComponent(a.dataset.need)+(a.dataset.vendor?'&vendor='+encodeURIComponent(a.dataset.vendor):'')+'#match');
  });
  // 2. Phones: details in list rows open on tap
  document.addEventListener('click',function(e){
    var b=e.target.closest('.more-b');if(!b)return;
    var r=b.closest('.prod,.ag2'),o=r.classList.toggle('open');
    b.setAttribute('aria-expanded',o);b.textContent=o?'Hide details':b.dataset.t;
  });
  // 3. Phones: main buttons follow the reader on reviews and comparisons
  var box=document.querySelector('.pp-btns'),cols=[].slice.call(document.querySelectorAll('.vs-col')),links=[],anchor=box;
  if(box){
    links=[].slice.call(box.querySelectorAll('a')).filter(function(a){return !/^#/.test(a.getAttribute('href'));}).slice(0,2).map(function(a){return a.cloneNode(true);});
    if(links[1]&&/compare|table/.test(links[1].getAttribute('href')))links.length=1;
    if(links.length===1){var m=document.querySelector('.s-match a');if(m){m=m.cloneNode(true);m.className='btn-o';m.textContent='Get matched';links.push(m);}}
  }else if(cols.length){
    anchor=document.querySelector('.vs-cols');
    links=cols.map(function(c){var a=c.querySelector('.btn').cloneNode(true);a.textContent='Visit '+c.querySelector('.vs-id b').textContent+' ↗';return a;});
  }
  if(!links.length)return;
  var bar=document.createElement('div');bar.className='follow-bar';links.forEach(function(a){bar.appendChild(a);});document.body.appendChild(bar);
  var foot=document.querySelector('.foot');
  function upd(){bar.classList.toggle('show',anchor.getBoundingClientRect().bottom<60&&foot.getBoundingClientRect().top>innerHeight);}
  addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd();
})();
