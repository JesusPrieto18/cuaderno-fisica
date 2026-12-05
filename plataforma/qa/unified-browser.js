async page => {
 const root='http://127.0.0.1:8773/';
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 let figures=0;
 for(const width of [1440,390,320]){
  await page.setViewportSize({width,height:900});
  for(let n=18;n<=25;n++){
   await page.goto(root+`clase-${n}.html`);await page.evaluate(()=>document.fonts.ready);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`Desbordamiento ${n}/${width}`);
   const geometry=await page.locator('.course-figure:visible').evaluateAll(es=>es.map(e=>{const r=e.getBoundingClientRect(),p=e.parentElement.getBoundingClientRect();return {width:r.width,center:Math.abs(r.x+r.width/2-p.x-p.width/2)}}));
   assert(geometry.every(g=>g.width<=520.1&&g.center<2),`Figuras ${n}/${width}`);figures+=geometry.length;
   assert(await page.locator('.sears-recommendations [data-exercise]').count()>=10,'Práctica por clase');
   await page.evaluate(()=>scrollTo(0,700));
   assert(await page.locator('.masthead').evaluate(e=>Math.abs(e.getBoundingClientRect().top)<1),'Navbar sticky');
  }
 }
 await page.goto(root+'formulario.html');
 const formulas=await page.locator('.formula-entry:visible').count();
 await page.locator('#formula-module').selectOption('entropia');
 assert(await page.locator('.formula-module:visible').count()===1,'Filtro módulo');
 await page.locator('#formula-search').fill('entropia');assert(await page.locator('.formula-entry:visible').count()>0,'Filtro término');
 await page.locator('#formula-search').fill('sincoincidenciasxyz');assert(await page.locator('.formula-entry:visible').count()===0,'Filtro sin resultados');
 await page.goto(root+'buscar.html');await page.locator('#search').fill('iceberg');
 assert(await page.locator('#results a[href="clase-19.html"]').count()===1,'Buscar texto único');
 await page.goto(root+'calor-primera-ley-signos.html#fundamento');await page.waitForURL('**/clase-22.html#apartado-2');
 await page.goto(root+'clase-20.html#reconstruccion');
 await page.locator('#reconstruccion summary').first().click();assert(await page.locator('#reconstruccion').evaluate(e=>e.open),'Reconstrucción desplegable');
 await page.goto(root+'termico.html');
 const before=await page.locator('#gas-result').textContent();
 await page.locator('#volume').evaluate(e=>{e.value=e.max;e.dispatchEvent(new Event('input',{bubbles:true}))});
 assert(await page.locator('#gas-result').textContent()!==before,'Modelo de gas responde');
 await page.locator('#process-kind').selectOption('adiabatic');
 assert((await page.locator('#process-result').textContent()).length>20,'Proceso térmico');
 const c=await page.context().browser().newContext({javaScriptEnabled:false});const p=await c.newPage();
 await p.goto(root+'clase-22.html');assert(await p.locator('.katex').count()>20,'KaTeX sin JavaScript');await c.close();
 assert(errors.length===0,JSON.stringify(errors));
 return {widths:[1440,390,320],classes:8,figureChecks:figures,formulas,redirects:'passed',search:'passed',simulator:'passed',errors};
}
