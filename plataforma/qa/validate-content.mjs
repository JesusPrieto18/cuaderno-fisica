import fs from 'node:fs';
import {parseHTML} from 'linkedom';
import katex from 'katex';
const ids=['hidrostatica','calor','cinetica','entropia'];
const errors=[],summary=[];
for(const id of ids){const m=JSON.parse(fs.readFileSync(`dist/modulos/${id}.json`,'utf8'));
 for(const p of m.pages){const {document}=parseHTML(`<html><body>${p.html}</body></html>`);const rec=p.recommendations||[],form=p.formulas||[];
 if(new Set(rec.map(x=>x.number)).size<10)errors.push(`${id}/${p.id}: fewer than10 unique exercises`);
 if(rec.some(x=>!x.number||!x.page||!x.focus))errors.push(`${id}/${p.id}: incomplete exercise reference`);
 if(!document.querySelector('.concept-figure svg'))errors.push(`${id}/${p.id}: missing figure`);
 if(!form.length)errors.push(`${id}/${p.id}: no compendium formulas`);
 for(const el of document.querySelectorAll('.equation'))if(!el.hasAttribute('data-tex'))errors.push(`${id}/${p.id}: equation without TeX ${el.textContent.slice(0,80)}`);
 for(const el of document.querySelectorAll('[data-tex]')){try{katex.renderToString(el.getAttribute('data-tex'),{throwOnError:true,strict:'error',trust:false})}catch(e){errors.push(`${id}/${p.id}: ${e.message}`)}}
 for(const f of form){if(!f.symbols?.length||!f.conditions)errors.push(`${id}/${p.id}: formula missing definitions/conditions`);for(const t of [f.latex,...f.symbols.flatMap(s=>[s.latex,s.unit])])try{if(/[\x00-\x09\x0b-\x1f]/.test(t))throw Error('Control character in TeX: '+JSON.stringify(t));katex.renderToString(t,{throwOnError:true,strict:'error',trust:false})}catch(e){errors.push(`${id}/${p.id} catalog: ${e.message}`)}}
 const clone=document.body.cloneNode(true);for(const el of clone.querySelectorAll('[data-tex]'))el.remove();if(/[_^]\s*\{|\\(?:frac|mathrm|Delta|rho|int)\b/.test(clone.textContent))errors.push(`${id}/${p.id}: literal TeX outside mathematical markup`);
 summary.push({module:id,page:p.id,exercises:rec.length,formulas:form.length,math:document.querySelectorAll('[data-tex]').length,figures:document.querySelectorAll('.concept-figure svg').length});
 }}
fs.writeFileSync('qa/content-report.json',JSON.stringify({summary,errors},null,2));
console.log(JSON.stringify({lessons:summary.length,exercises:summary.reduce((a,p)=>a+p.exercises,0),formulas:summary.reduce((a,p)=>a+p.formulas,0),errors},null,2));if(errors.length)process.exitCode=1;
