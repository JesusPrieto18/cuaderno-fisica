async page => {
 const root='http://127.0.0.1:8774/';const assert=(v,m)=>{if(!v)throw Error(m)};
 const errors=[];page.on('pageerror',e=>errors.push(e.message));const results=[];
 for(const width of [320,390,768,820,1024,1280]){
  await page.setViewportSize({width,height:900});
  for(const name of ['index.html','clase-22.html','formulario.html','laboratorios.html','laboratorio.html','termico.html']){
   await page.goto(root+name);await page.evaluate(()=>document.fonts.ready);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`Overflow ${name}/${width}`);
  }
  await page.goto(root+'clase-22.html');
  const header=await page.locator('.masthead').evaluate(e=>e.getBoundingClientRect().height);
  if(width<=1100){
   assert(header<120,'Encabezado compacto');
   assert(!await page.locator('.site-menu').evaluate(e=>e.open),'Menú cerrado');
   assert(!await page.locator('.course-sidebar details').evaluate(e=>e.open),'Índice plegado');
   await page.locator('.site-menu>summary').click();
   assert(await page.locator('.topnav a').first().isVisible(),'Menú accesible');
   const targets=await page.locator('.topnav a').evaluateAll(es=>es.map(e=>e.getBoundingClientRect().height));
   assert(targets.every(h=>h>=44),'Objetivos táctiles');
   await page.keyboard.press('Escape');assert(!await page.locator('.site-menu').evaluate(e=>e.open),'Escape cierra');
   await page.locator('.course-sidebar summary').click();
   await page.locator('.course-sidebar a[href="#apartado-3"]').click();
   assert(!await page.locator('.course-sidebar details').evaluate(e=>e.open),'Índice cierra al elegir');
   await page.waitForTimeout(150);
   const top=await page.locator('#apartado-3').evaluate(e=>e.getBoundingClientRect().top);
   assert(top>=header-1 && top<header+90,`Ancla libre del encabezado: ${top}`);
  } else assert(await page.locator('.topnav a').first().isVisible(),'Navegación escritorio');
  results.push({width,header});
 }
 await page.setViewportSize({width:844,height:390});await page.goto(root+'clase-22.html');
 assert(await page.locator('.masthead').evaluate(e=>e.getBoundingClientRect().height)<80,'Horizontal compacto');
 await page.locator('.site-menu>summary').click();await page.locator('.topnav a[href="formulario.html"]').click();
 await page.waitForURL('**/formulario.html');
 await page.setViewportSize({width:390,height:844});
 await page.locator('#formula-module').selectOption('calor');assert(await page.locator('.formula-module:visible').count()===1,'Filtro táctil');
 await page.goto(root+'termico.html');const before=await page.locator('#gas-result').textContent();
 await page.locator('#volume').evaluate(e=>{e.value=e.max;e.dispatchEvent(new Event('input'))});assert(await page.locator('#gas-result').textContent()!==before,'Simulador');
 const c=await page.context().browser().newContext({javaScriptEnabled:false,viewport:{width:390,height:844}});const p=await c.newPage();await p.goto(root+'clase-22.html');assert(await p.locator('.topnav a').first().isVisible(),'Menú sin JS');await c.close();
 assert(!errors.length,JSON.stringify(errors));return {results,pagesPerWidth:6,menu:'passed',anchors:'passed',touchTargets:'passed',noJavaScript:'passed',errors};
}
