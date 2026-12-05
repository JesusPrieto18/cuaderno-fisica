/* Native disclosures remain usable if JavaScript is unavailable. */
(() => {
 const small=window.matchMedia('(max-width: 1100px)');
 const menu=document.querySelector('.site-menu');
 const outline=document.querySelector('.course-sidebar details');
 const configure=()=>{
  if(menu)menu.open=!small.matches;
  if(outline)outline.open=!small.matches;
  const bar=document.querySelector('.modulebar');
  const current=bar?.querySelector('[aria-current]');
  if(current)bar.scrollLeft=current.offsetLeft-bar.offsetLeft-(bar.clientWidth-current.offsetWidth)/2;
 };
 const plots=()=>document.querySelectorAll('.thermal-plot').forEach(el=>{el.dataset.scrollable=String(el.scrollWidth>el.clientWidth+1)});
 plots();document.fonts?.ready.then(plots);window.addEventListener('resize',plots,{passive:true});
 configure();small.addEventListener('change',configure);
 menu?.addEventListener('click',event=>{
  if(small.matches&&event.target.closest('a'))menu.open=false;
 });
 document.addEventListener('keydown',event=>{
  if(event.key==='Escape'&&small.matches&&menu?.open){menu.open=false;menu.querySelector('summary').focus();}
 });
 document.addEventListener('click',event=>{
  if(small.matches&&menu?.open&&!menu.contains(event.target))menu.open=false;
 });
 outline?.addEventListener('click',event=>{
  if(small.matches&&event.target.closest('a'))outline.open=false;
 });
 document.addEventListener('toggle',()=>{
  if(typeof scrollableFigures==='function')requestAnimationFrame(scrollableFigures);
 },true);
})();
