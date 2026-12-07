import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {parseHTML} from 'linkedom';
import katex from 'katex';
const root=path.dirname(fileURLToPath(import.meta.url)), dist=path.join(root,'dist');
const checkOnly=process.argv.includes('--check');
const errors=[], counts={pages:0,expressions:0,display:0,inline:0};
for(const name of fs.readdirSync(dist).filter(x=>x.endsWith('.html'))){
 const file=path.join(dist,name),source=fs.readFileSync(file,'utf8');
 const {document}=parseHTML(source);
 // Los glosarios pueden reunir varios símbolos. Separarlos en fragmentos
 // permite saltos de línea naturales sin cortar subíndices ni expresiones.
 for(const el of document.querySelectorAll('.course-lesson li span[data-tex]')){
  if(el.classList.contains('equation'))continue;
  const value=el.dataset.tex;if(/[=<>]|\\(?:int|approx|propto|leq|geq)/.test(value))continue;
  let depth=0,start=0;const parts=[];
  for(let i=0;i<value.length;i++){
   if(value[i]==='{')depth++;else if(value[i]==='}')depth--;
   else if(value[i]===','&&depth===0&&value[i-1]!=='\\'&&!(/[0-9]/.test(value[i-1]||'')&&/[0-9]/.test(value[i+1]||''))){parts.push(value.slice(start,i).trim());start=i+1;}
  }
  if(!parts.length)continue;parts.push(value.slice(start).trim());
  if(parts.some(s=>!s))continue;
  const nodes=[];parts.forEach((part,i)=>{if(i)nodes.push(document.createTextNode(', '));const span=document.createElement('span');span.dataset.tex=part;nodes.push(span);});el.replaceWith(...nodes);
 }
 for(const el of document.querySelectorAll('[data-tex]')){
  const tex=el.getAttribute('data-tex');
  const display=el.classList.contains('equation')||el.getAttribute('data-display')==='true';
  try{
   const rendered=katex.renderToString(tex,{displayMode:display,throwOnError:true,strict:'error',trust:false,output:'htmlAndMathml',maxExpand:1000});
   el.innerHTML=rendered;el.setAttribute('data-math-rendered','true');counts.expressions++;counts[display?'display':'inline']++;
  }catch(e){errors.push({page:name,tex,error:e.message});}
 }
 if(!document.querySelector('link[data-katex]')){
  const link=document.createElement('link');link.rel='stylesheet';link.href='assets/katex/katex.min.css';link.setAttribute('data-katex','');document.head.append(link);
 }
 if(!document.querySelector('link[href="math-layout.css"]')){const link=document.createElement('link');link.rel='stylesheet';link.href='math-layout.css';document.head.append(link);}
 const prior=document.querySelector('link[href="reading.css"]');if(prior)prior.remove();const reading=document.createElement('link');reading.rel='stylesheet';reading.href='reading.css';document.head.append(reading);
 const oldCourse=document.querySelector('link[href="course.css"]');if(oldCourse)oldCourse.remove();const courseStyle=document.createElement('link');courseStyle.rel='stylesheet';courseStyle.href='course.css';document.head.append(courseStyle);
 for(const selector of ['link[href="responsive.css"]','script[src="responsive.js"]'])document.querySelector(selector)?.remove();
 const responsive=document.createElement('link');responsive.rel='stylesheet';responsive.href='responsive.css';document.head.append(responsive);
 const navigation=document.createElement('script');navigation.src='responsive.js';navigation.defer=true;document.head.append(navigation);
 if(!checkOnly)fs.writeFileSync(file,document.toString());
 counts.pages++;
}
fs.mkdirSync(path.join(root,'qa'),{recursive:true});
fs.writeFileSync(path.join(root,'qa/math-report.json'),JSON.stringify({version:katex.version,...counts,errors},null,2));
if(errors.length){console.error(JSON.stringify(errors,null,2));process.exitCode=1}else console.log(JSON.stringify({version:katex.version,...counts,errors:0}));
if(!checkOnly){
 const target=path.join(dist,'assets/katex');fs.mkdirSync(target,{recursive:true});
 fs.copyFileSync(path.join(root,'node_modules/katex/dist/katex.min.css'),path.join(target,'katex.min.css'));
 fs.cpSync(path.join(root,'node_modules/katex/dist/fonts'),path.join(target,'fonts'),{recursive:true});
 fs.copyFileSync(path.join(root,'node_modules/katex/LICENSE'),path.join(target,'LICENSE'));
}
