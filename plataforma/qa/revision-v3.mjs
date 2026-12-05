import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {parseHTML} from 'linkedom';
const read=name=>parseHTML(fs.readFileSync(path.join('dist',name),'utf8')).document;
const modules=['hidrostatica','calor','cinetica','entropia'].map(id=>JSON.parse(fs.readFileSync(`dist/modulos/${id}.json`,'utf8')));
let figureCount=0;
for(const m of modules)for(const p of m.pages){
 const doc=read(`${m.id}-${p.id}.html`);
 assert(doc.querySelector('#fundamento'),`Fundamento: ${p.id}`);
 assert.equal(doc.querySelectorAll('#fundamento').length,1,`Ancla única: ${p.id}`);
 const headings=[...doc.querySelectorAll('.lesson h2')].filter(h=>!h.closest('.exercise,.sears-recommendations')&&!/^(Ejercicio|Referencia|Lectura y alcance|Símbolos)/.test(h.textContent));
 for(const h of headings)assert(h.nextElementSibling?.classList.contains('concept-intro'),`Explicación sin figura: ${p.id}: ${h.textContent}`);
 for(const img of doc.querySelectorAll('.concept-intro img')){assert(img.getAttribute('alt').length>20);assert(fs.existsSync(path.join('dist',img.getAttribute('src'))));figureCount++}
 for(const el of doc.querySelectorAll('[data-tex]'))assert(!/(?:T|t)\s*\/\s*(?:\\mathrm\{K\}|\{\}\^\\circ)/.test(el.getAttribute('data-tex')),`Notación retirada: ${p.id}`);
 assert(!doc.querySelector('.katex-error'));
}
const doc=read('formulario.html');
assert.equal(doc.querySelectorAll('.formula-grid').length,24);
assert.equal(doc.querySelectorAll('.formula-grid .formula-entry').length,121);
const select=doc.querySelector('#formula-module');Object.defineProperty(select,'value',{value:'all',writable:true});
const query=doc.querySelector('#formula-search');query.value='';
const ctx=vm.createContext({document:doc});vm.runInContext(fs.readFileSync('dist/formulario.js','utf8'),ctx);
assert.match(doc.querySelector('#formula-count').textContent,/121/);
select.value='calor';vm.runInContext('filter()',ctx);
assert.equal([...doc.querySelectorAll('.formula-module')].filter(e=>!e.hidden).length,1);
assert(!doc.querySelector('#calor').hidden);
query.value='fahrenheit';vm.runInContext('filter()',ctx);
assert([...doc.querySelectorAll('#calor .formula-entry')].filter(e=>!e.hidden).length>=1);
query.value='sin-coincidencias-qa';vm.runInContext('filter()',ctx);
assert.equal([...doc.querySelectorAll('.formula-module')].filter(e=>!e.hidden).length,0);
query.value='';select.value='all';vm.runInContext('filter()',ctx);
assert.match(doc.querySelector('#formula-count').textContent,/121/);
assert.equal(read('laboratorios.html').querySelectorAll('.lab-catalog>li').length,7);
assert.equal(read('termico.html').querySelectorAll('.experiments-grid>section').length,6);
for(const name of fs.readdirSync('dist').filter(f=>f.endsWith('.html'))){
 const d=read(name);
 for(const el of d.querySelectorAll('[data-tex]'))assert(!/(?:T|t)\s*\/\s*(?:\\mathrm\{K\}|\{\}\^\\circ)/.test(el.getAttribute('data-tex')),`Notación retirada en ${name}`);
 const ids=[...d.querySelectorAll('[id]')].map(e=>e.id);assert.equal(ids.length,new Set(ids).size,`IDs duplicados: ${name}`);
}
const report={lessons:24,formulas:121,figuresAlongsideExplanations:figureCount,localFigures:59,filterChecks:'passed',figureCoverage:'passed',uniqueIds:'passed',browserLayout:'unverified: Chrome launch blocked by sandbox socket permissions',publication:'not performed in this revision',scope:'24 reference topics; class coverage tested separately',transcriptsRetrieved:JSON.parse(fs.readFileSync('../conocimiento/auditoria/fuentes.json','utf8')).filter(s=>s.status==='disponible').length};
fs.writeFileSync('qa/revision-v3-summary.json',JSON.stringify(report,null,2)+'\n');console.log(report);
