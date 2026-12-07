import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {parseHTML} from 'linkedom';
const read=name=>parseHTML(fs.readFileSync(path.join('dist',name),'utf8')).document;
const selection=JSON.parse(fs.readFileSync('dist/course-selection.json','utf8'));
const doc=read('formulario.html');
const total=selection.formulas.length;
assert(total>30 && total<121,'Formulario depurado sin vaciar el recorrido');
assert.equal(doc.querySelectorAll('.formula-entry').length,total);
assert.equal(new Set(selection.formulas.map(f=>f.title)).size,total);
for(const f of selection.formulas){
 const card=doc.getElementById(f.id);
 assert(card?.querySelector('.symbol-list li'));
 assert(card.querySelector('.formula-conditions'));
 for(const context of f.contexts) assert(card.querySelector(`a[href="${context.url}"]`));
}
const optional=read('ampliaciones.html');
for(const title of selection.optional){
 assert(!selection.formulas.some(f=>f.title===title));
 assert(optional.body.textContent.includes(title));
}
assert(optional.body.textContent.includes('No se consideran excluidas del examen'));
const sourceRecommendations=new Map();
for(const name of fs.readdirSync('content').filter(n=>n.startsWith('sears-inventory-'))){
 for(const c of JSON.parse(fs.readFileSync('content/'+name)).chapters)for(const section of c.sections)for(const r of section.exercises)sourceRecommendations.set(r.number,r);
}
const usedExercises=new Set();
for(let n=18;n<=25;n++){
 const d=read(`clase-${n}.html`);
 const recommendations=[...d.querySelectorAll('.sears-recommendations [data-exercise]')];
 assert(new Set(recommendations.map(e=>e.dataset.exercise)).size>=10);
 for(const r of recommendations){
  const page=Number(r.textContent.match(/p\. (\d+)/)[1]);const original=sourceRecommendations.get(r.dataset.exercise);
  assert(original && original.page===page,'Página impresa verificada');
  assert.equal(r.dataset.category,original.category,'Categoría original conservada');
  assert(!usedExercises.has(r.dataset.exercise),'Referencia repetida entre clases: '+r.dataset.exercise);usedExercises.add(r.dataset.exercise);
 }
 const groups=[...d.querySelectorAll('.exercise-group')];
 assert(groups.some(g=>g.dataset.category==='section'));assert(groups.some(g=>g.dataset.category==='general'));
 for(const g of groups){assert(g.querySelectorAll('[data-exercise],[data-own-exercise]').length>=10,'Diez por grupo');if(g.querySelectorAll('[data-exercise]').length<10)assert(g.querySelector('.editorial-note'),'Suplemento identificado');}
 for(const e of d.querySelectorAll('[data-own-exercise]')){assert(e.querySelector('details .equation'));assert.match(e.textContent,/Ejercicio propio/);}
 for(const e of d.querySelectorAll('.own-exercise [data-tex],.self-check [data-tex],.course-practice [data-tex]')){
  assert(!/[\x00-\x09\x0B-\x1F]/.test(e.dataset.tex),'Escape de control en TeX');
  if(/[=<>]|\\(?:int|approx|propto|leq|geq)/.test(e.dataset.tex))assert(e.classList.contains('equation'),'Relación de práctica fuera de cuadro: '+e.dataset.tex);
 }
 assert(!d.querySelector('.masthead a[href="temas.html"]'));
 for(const img of d.querySelectorAll('.course-figure img')){
  assert.equal(img.parentElement.tagName,'A');
  assert.equal(img.parentElement.getAttribute('href'),img.getAttribute('src'));
 }
}
const select=doc.querySelector('#formula-module');Object.defineProperty(select,'value',{value:'all',writable:true});
const query=doc.querySelector('#formula-search');query.value='';
const ctx=vm.createContext({document:doc});vm.runInContext(fs.readFileSync('dist/formulario.js','utf8'),ctx);
assert(doc.querySelector('#formula-count').textContent.startsWith(String(total)));
select.value='calor';vm.runInContext('filter()',ctx);
assert.equal([...doc.querySelectorAll('.formula-module')].filter(e=>!e.hidden).length,1);
assert(!doc.querySelector('#calor').hidden);
query.value='fahrenheit';vm.runInContext('filter()',ctx);
assert([...doc.querySelectorAll('#calor .formula-entry')].some(e=>!e.hidden));
query.value='sin-coincidencias-qa';vm.runInContext('filter()',ctx);
assert([...doc.querySelectorAll('.formula-module')].every(e=>e.hidden));
query.value='';select.value='all';vm.runInContext('filter()',ctx);
assert(doc.querySelector('#formula-count').textContent.startsWith(String(total)));
assert.equal(read('laboratorios.html').querySelectorAll('.lab-catalog>li').length,7);
assert.equal(read('termico.html').querySelectorAll('.experiments-grid>section').length,6);
for(const name of fs.readdirSync('dist').filter(f=>f.endsWith('.html'))){
 const d=read(name);
 const ids=[...d.querySelectorAll('[id]')].map(e=>e.id);assert.equal(ids.length,new Set(ids).size,`IDs duplicados: ${name}`);
 assert(!d.querySelector('.katex-error'));
}
const report={classes:8,formulas:total,optionalFormulas:selection.optional.length,searsRecommendations:Object.values(selection.recommendations).reduce((a,r)=>a+r.length,0),legacyRedirects:24,filterChecks:'passed',uniqueIds:'passed',browserLayout:'checked separately'};
fs.writeFileSync('qa/revision-v3-summary.json',JSON.stringify(report,null,2)+'\n');console.log(report);
