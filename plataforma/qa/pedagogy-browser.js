async page => {
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const assert=(v,m)=>{if(!v)throw Error(m)};const checks=[];
 for(const width of [320,390,768,1024,1280]){
  await page.setViewportSize({width,height:900});
  for(let n=18;n<=25;n++){
   await page.goto(`http://127.0.0.1:8774/clase-${n}.html`);
   await page.evaluate(()=>document.fonts.ready);
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`Desborde ${n}/${width}`);
   assert(await page.locator('.development-result .katex').count()>0,'Resultados renderizados');
   const own=page.locator('.own-exercise').first();
   if(await own.count()){
    await own.locator('summary').click();
    assert(await own.locator('details').evaluate(e=>e.open),'Solución desplegable');
    assert(await own.locator('details .katex').count()>0,'Solución matemática');
   }
   const self=page.locator('.self-check details');await self.locator('summary').click();
   assert(await self.evaluate(e=>e.open),'Autoevaluación accesible');
   assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),`Desborde al abrir solución ${n}/${width}`);
   checks.push({width,class:n});
  }
 }
 await page.goto('http://127.0.0.1:8774/lecturas.html');
 assert(await page.locator('a[href*="openstax.org"]').count()>=27,'Referencias de contraste');
 assert(!errors.length,JSON.stringify(errors));return {checks,errors};
}
