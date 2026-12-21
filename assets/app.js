(function(){
  var rows=[].slice.call(document.querySelectorAll('.row')),q=document.getElementById('q'),none=document.getElementById('none'),cat='';
  function run(){var s=(q&&q.value||'').toLowerCase().trim(),n=0;
    rows.forEach(function(r){var ok=(!cat||r.dataset.cat===cat)&&(!s||r.dataset.s.indexOf(s)>-1);r.hidden=!ok;if(ok)n++});
    if(none)none.hidden=n>0}
  if(q)q.addEventListener('input',run);
  [].forEach.call(document.querySelectorAll('.cat'),function(b){b.addEventListener('click',function(){
    document.querySelectorAll('.cat').forEach(function(x){x.classList.remove('on')});b.classList.add('on');cat=b.dataset.cat;run()})});
  var t=document.getElementById('theme');
  if(t)t.addEventListener('click',function(){var d=document.documentElement,v=d.dataset.theme==='dark'?'light':'dark';d.dataset.theme=v;try{localStorage.setItem('rh-theme',v)}catch(e){}});
})();
