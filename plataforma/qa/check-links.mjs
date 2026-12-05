import fs from 'node:fs';import path from 'node:path';import {parseHTML} from 'linkedom';
const root=path.resolve('dist'),docs=new Map();for(const name of fs.readdirSync(root).filter(x=>x.endsWith('.html')))docs.set(path.join(root,name),parseHTML(fs.readFileSync(path.join(root,name),'utf8')).document);
const errors=[];
for(const [file,doc] of docs)for(const el of doc.querySelectorAll('[href],[src]'))for(const attr of ['href','src']){const raw=el.getAttribute(attr);if(!raw||/^(?:https?:|data:|mailto:|javascript:|\/\/)/.test(raw))continue;const [url,hash]=raw.split('#');const dest=url?path.resolve(path.dirname(file),decodeURIComponent(url)):file;if(!fs.existsSync(dest))errors.push({page:path.basename(file),raw});else if(hash&&docs.has(dest)&&!docs.get(dest).getElementById(decodeURIComponent(hash)))errors.push({page:path.basename(file),raw,reason:'anchor'});}
console.log(JSON.stringify({pages:docs.size,errors},null,2));if(errors.length)process.exitCode=1;
