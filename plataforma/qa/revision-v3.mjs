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
for(const name of ['hidrostatica','calor','cinetica','entropia']){
 const m=JSON.parse(fs.readFileSync(`dist/modulos/${name}.json`));
 for(const p of m.pages)for(const r of p.recommendations)sourceRecommendations.set(`${r.number}:${r.page}`,true);
}
for(let n=18;n<=25;n++){
 const d=read(`clase-${n}.html`);
 const recommendations=[...d.querySelectorAll('.sears-recommendations [data-exercise]')];
 assert(new Set(recommendations.map(e=>e.dataset.exercise)).size>=10);
 for(const r of recommendations){
  const page=r.textContent.match(/p\. (\d+)/)[1];
  assert(sourceRecommendations.has(`${r.dataset.exercise}:${page}`),'Referencia de Sears preservada');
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
