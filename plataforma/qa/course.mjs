import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {parseHTML} from 'linkedom';

const data=JSON.parse(fs.readFileSync('../conocimiento/base-conocimiento.json','utf8'));
const read=name=>parseHTML(fs.readFileSync(path.join('dist',name),'utf8')).document;
const norm=text=>text.replace(/\s+/g,' ').trim();
const original=element=>{
 if(element.hasAttribute('data-source-text'))return element.getAttribute('data-source-text');
 const clone=element.cloneNode(true);
 for(const el of clone.querySelectorAll('[data-source-text]'))el.replaceWith(clone.ownerDocument.createTextNode(el.getAttribute('data-source-text')));
 // Los títulos y párrafos mantienen la separación semántica de los TXT.
 for(const el of clone.querySelectorAll('h3'))el.append(clone.ownerDocument.createTextNode(' '));
 return clone.textContent;
};
const developments={};
for(const f of fs.readdirSync('content').filter(f=>/^formula-lessons-.*\.json$/.test(f)))for(const [n,v] of Object.entries(JSON.parse(fs.readFileSync('content/'+f)).classes))developments[n]={...developments[n],...v};
const teachingText=element=>{const copy=element.cloneNode(true);for(const math of copy.querySelectorAll('[data-tex]'))math.textContent=math.dataset.tex;return norm(copy.textContent).replace(/\s*,\s*/g,',')};
function checkDevelopment(element,spec){
 for(const [key,selector] of Object.entries({concept:'.development-concept',origin:'.development-origin',result:'.development-result',application:'.development-application'})){
  if(!spec[key])continue;const actual=element.querySelector(selector);assert(actual,key);const copy=actual.cloneNode(true);copy.querySelector('h3').remove();assert.equal(teachingText(copy),teachingText(parseHTML('<div>'+spec[key]+'</div>').document.querySelector('div')),key);
 }
 const steps=[...element.querySelectorAll('.derivation-steps>li')];assert.equal(steps.length,spec.steps.length);
 steps.forEach((step,i)=>assert.equal(teachingText(step),teachingText(parseHTML('<div>'+spec.steps[i]+'</div>').document.querySelector('div'))));
 assert(element.querySelector('.development-result .equation'));
 for(const m of element.querySelectorAll('.formula-development [data-tex]'))if(/[=<>]|\\(?:int|propto|leq|geq)/.test(m.dataset.tex))assert(m.classList.contains('equation'),'Relación fuera de un cuadro: '+m.dataset.tex);
}
let sections=0,paragraphs=0,figures=0;
for(let number=18;number<=25;number++){
 const doc=read(`clase-${number}.html`), source=data.knowledge[number];
 assert.equal(doc.querySelectorAll('h1').length,1);
 assert.equal(doc.body.dataset.lesson,`clases/${number}`);
 const actual=[...doc.querySelectorAll('[data-knowledge-section]')];
 assert.equal(actual.length,source.sections.length);
 for(let index=0;index<source.sections.length;index++){
  const item=source.sections[index], element=actual[index];
  assert.equal(element.dataset.knowledgeSection,`${number}:${index}`);
  assert.equal(element.querySelector('h2').textContent,item.title);
  checkDevelopment(element,developments[number].sections[index+1]);
  assert(element.querySelector('figure img'));
  assert(!element.querySelector('.course-links a'), 'No duplicar la lectura en temas paralelos');
  sections++;paragraphs+=item.text.split('\n\n').length;
 }
 const reconstruction=data.reconstructions.find(r=>r.class_number===number);
 if(reconstruction){
  const element=doc.querySelector('[data-reconstruction]');
  assert.equal(element.dataset.reconstruction,reconstruction.missing_video_id);
  assert.match(element.querySelector('.editorial-note').textContent,/inferida/);
  checkDevelopment(element,developments[number].reconstruction);
  assert.equal(element.previousElementSibling.id,number===25?'apartado-4':'apartado-2');
  assert.equal(element.nextElementSibling.id,number===25?'apartado-5':'apartado-3');
  paragraphs+=reconstruction.text.split('\n\n').length;
 }else assert.equal(doc.querySelectorAll('[data-reconstruction]').length,0);
 assert.equal(doc.querySelectorAll('[data-complement-source]').length,1);
 for(const img of doc.querySelectorAll('.course-figure img')){
  assert(img.getAttribute('alt').length>40);
  assert(fs.existsSync(path.join('dist',img.getAttribute('src'))));figures++;
 }
 assert(!doc.querySelector('.katex-error'));
 for(const math of doc.querySelectorAll('.equation'))assert(math.querySelector('math'),`MathML en clase ${number}`);
 const pager=doc.querySelector('.pager');
 if(number>18)assert(pager.querySelector(`[href="clase-${number-1}.html"]`));
 if(number<25)assert(pager.querySelector(`[href="clase-${number+1}.html"]`));
 assert(fs.readFileSync(`dist/textos/clases/clase-${number}.txt`).equals(fs.readFileSync(`../conocimiento/clases/clase-${number}.txt`)));
}
const index=read('index.html');
assert.equal(index.querySelectorAll('.course-list>li').length,8);
assert.equal(index.querySelector('.course-list a').getAttribute('href'),'clase-18.html');
assert.equal(read('temas.html').querySelectorAll('.catalog ol>li').length,24);
for(const module of ['hidrostatica','calor','cinetica','entropia']){
 const m=JSON.parse(fs.readFileSync(`dist/modulos/${module}.json`));
 for(const p of m.pages){
  const doc=read(`${module}-${p.id}.html`);
  assert(doc.querySelector('link[rel=canonical]'),`Enlace antiguo: ${p.id}`);
  assert(!doc.querySelector('.exercise'), 'Las páginas antiguas no duplican el contenido');
 }
}

// Progreso: el historial de los 24 temas no se cuenta como clases completadas.
const store=new Map([['fs1112-progress-v1',JSON.stringify(['calor/primera-ley-signos','clases/18'])]]);
function activate(doc){
 doc.querySelector('.masthead')?.remove();
 const win={addEventListener(){},print(){}};
 const localStorage={getItem:k=>store.get(k),setItem:(k,v)=>store.set(k,v)};
 const ctx=vm.createContext({document:doc,window:win,localStorage});
 vm.runInContext(fs.readFileSync('dist/app.js','utf8'),ctx);
 return ctx;
}
activate(index);
assert.match(index.querySelector('[data-progress-text]').textContent,/^1 clases/);
assert.equal(index.querySelector('[data-progress]').value,1);
const lesson=read('clase-19.html');activate(lesson);
lesson.querySelector('[data-complete]').click();
assert.equal(lesson.querySelector('[data-complete]').getAttribute('aria-pressed'),'true');
const reloaded=read('clase-19.html');activate(reloaded);
assert.equal(reloaded.querySelector('[data-complete]').getAttribute('aria-pressed'),'true');
reloaded.querySelector('[data-expand]').click();
assert([...reloaded.querySelectorAll('.lesson details')].every(el=>el.open));
const updated=read('index.html');activate(updated);
assert.match(updated.querySelector('[data-progress-text]').textContent,/^2 clases/);

// Buscar conduce al texto único de las clases.
const search=read('buscar.html');const ctx=activate(search);
vm.runInContext(fs.readFileSync('dist/search-index.js','utf8'),ctx);
assert.equal(ctx.window.SEARCH_INDEX.length,8);
for(const [word,url] of [['iceberg','clase-19.html'],['dilatacion','clase-20.html'],['cámaras','clase-25.html']]){
 search.querySelector('#search').value=word;
 search.querySelector('#search').dispatchEvent(new search.defaultView.Event('input'));
 assert(search.querySelector(`#results a[href="${url}"]`),`Búsqueda: ${word}`);
}
const report={classes:8,sourceSections:sections,sourceParagraphsIncludingReconstructions:paragraphs,
 inferredBridges:3,figuresInClasses:figures,newFigures:10,complementaryExercises:8,
 legacyRedirects:24,searchEntries:8,textCoverage:'editorial development verified against authored sections; original TXT archived unchanged',downloads:'identical to source TXT',
 sourceOrder:'passed',navigation:'passed',progressAndPersistence:'passed',search:'passed',
 browserLayout:'not evaluated by this DOM check'};
fs.writeFileSync('qa/course-report.json',JSON.stringify(report,null,2)+'\n');
console.log(report);
