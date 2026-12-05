from pathlib import Path
import json, html, re, subprocess, sys
P=Path(__file__).parent; D=P/'dist'
ids=['hidrostatica','calor','cinetica','entropia']; hours=[6,8,4,6]
mods=[json.loads((D/'modulos'/f'{i}.json').read_text()) for i in ids]
for m in mods:
 for page in m['pages']: page['title']=re.sub(r'^\d+\.\s*','',page['title'])
flat=[(m,p) for m in mods for p in m['pages']]
sys.path.insert(0,str(P/'content'))
from course import prepare, index_body, lesson_body, topic_context
course_lessons, course_topics = prepare(mods)
def esc(s): return html.escape(str(s),quote=True)
def url(m,p): return m['id']+'-'+p['id']+'.html'
def header(active=''):
 links=[('index.html','Clases'),('temas.html','Temas'),('buscar.html','Buscar'),('formulario.html','Formulario'),('laboratorios.html','Laboratorio'),('referencia.html','Unidades')]
 main=''.join(f'<a href="{u}"'+(' aria-current="page"' if active==u else '')+f'>{t}</a>' for u,t in links)
 classes=''.join(f'<a href="{c["url"]}"'+(' aria-current="page"' if active==c['url'] else '')+f'>Clase {c["number"]}</a>' for c in course_lessons)
 return '<header class="masthead"><div class="topline"><a class="brand" href="index.html">Cuaderno de Física<span>FS-1112 · Hidrostática y termodinámica</span></a><nav class="topnav" aria-label="Navegación principal">'+main+'</nav></div><nav class="modulebar" aria-label="Recorrido de clases">'+classes+'</nav></header>'
def shell(title,body,active='',lesson='',extra=''):
 return '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Guía de estudio FS-1112: conceptos, unidades SI y ejercicios resueltos de hidrostática y termodinámica."><title>'+esc(title)+' | Cuaderno de Física</title><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="lab-thermal.css"><script defer src="app.js"></script></head><body data-lesson="'+esc(lesson)+'"><a class="skip" href="#contenido">Saltar al contenido</a>'+header(active)+'<main id="contenido" class="wrap">'+body+'</main><footer class="footer">Guía independiente de estudio · Programa FS-1112 (abril de 2017).<br>Clases 18–25 de Canal USB · Sears–Zemansky y Douglas Figueroa como apoyo. <a href="fuentes.html">Fuentes, alcance y convenciones</a>.</footer>'+extra+'</body></html>'
cards=''
for i,m in enumerate(mods):
 cards+=f'<section class="module" id="{m["id"]}"><h2>{esc(m["title"])}</h2><p>{esc(m["intro"])}</p><ol>'+''.join(f'<li><a href="{url(m,p)}">{esc(p["title"])}</a></li>' for p in m['pages'])+'</ol></section>'
themes='<h1>Consulta por temas</h1><p>Los cuatro módulos reúnen las explicaciones ampliadas, los ejercicios y las referencias de la guía. Para estudiar siguiendo el orden de exposición, utiliza el <a href="index.html">recorrido de las clases 18 a 25</a>.</p><div class="catalog">'+cards+'</div>'
(D/'temas.html').write_text(shell('Consulta por temas',themes,'temas.html'))
(D/'index.html').write_text(shell('Clases de Física II',index_body(course_lessons),'index.html'))
search=[]
for lesson in course_lessons:
 (D/lesson['url']).write_text(shell('Clase '+str(lesson['number'])+'. '+lesson['title'],lesson_body(lesson,course_lessons),lesson['url'],'clases/'+str(lesson['number'])))
 search.append(dict(title='Clase '+str(lesson['number'])+'. '+lesson['title'],module='Recorrido de clases',url=lesson['url'],text=re.sub('<[^>]+>',' ',lesson['html'])))
for index,(m,p) in enumerate(flat):
 side='<aside class="sidebar"><p class="meta">Consulta en este módulo</p><nav aria-label="Lecciones del módulo"><ol>'+''.join('<li><a href="'+url(m,q)+'"'+(' aria-current="page"' if q['id']==p['id'] else '')+'>'+esc(q['title'])+'</a></li>' for q in m['pages'])+'</ol></nav><p><a href="formulario.html#'+m['id']+'">Formulario del módulo</a></p><a href="referencia.html">Consultar unidades y constantes</a></aside>'
 controls=('<p class="note"><a href="'+('laboratorio.html' if m['id']=='hidrostatica' else 'termico.html#'+{'calor':'mezcla','cinetica':'gas','entropia':'carnot'}[m['id']])+'">Explora el modelo en el laboratorio interactivo</a>.</p>')+'<div class="tools"><button data-complete aria-pressed="false">Marcar como estudiada</button><button class="secondary" data-expand>Mostrar respuestas</button><button class="secondary" data-print>Imprimir lección</button></div><p data-storage role="status" class="meta"></p>'
 pager='<nav class="pager" aria-label="Consulta de temas relacionados">'
 if index: pager+=f'<a href="{url(*flat[index-1])}">Tema anterior: {esc(flat[index-1][1]["title"])}</a>'
 if index+1<len(flat):pager+=f'<a href="{url(*flat[index+1])}">Tema siguiente: {esc(flat[index+1][1]["title"])}</a>'
 pager+='</nav>'
 content=re.sub(r'(<table(?:\s[^>]*)?>.*?</table>)',r'<div class="table-wrap">\1</div>',p['html'],flags=re.S)
 body='<div class="study-layout">'+side+'<article class="lesson"><p class="meta">'+esc(m['title'])+'</p><h1>'+esc(p['title'])+'</h1>'+topic_context(p['id'],course_topics)+content+controls+pager+'</article></div>'
 (D/url(m,p)).write_text(shell(p['title'],body,m['id'],m['id']+'/'+p['id']))
 search.append(dict(title=p['title'],module=m['title'],url=url(m,p),text=re.sub('<[^>]+>',' ',p['html'])))
(D/'search-index.js').write_text('window.SEARCH_INDEX='+json.dumps(search,ensure_ascii=False)+';')
(D/'buscar.html').write_text(shell('Buscar en la guía','<h1>Encuentra una idea</h1><label for="search">Buscar en todas las lecciones</label><div class="searchbox"><input id="search" type="search" placeholder="Por ejemplo: presión, entropía, calor específico" autocomplete="off"></div><p id="count" class="meta" role="status">Busca un concepto, una magnitud o una ley.</p><div id="results" class="results"></div><noscript>La búsqueda necesita JavaScript. Puedes acceder a todas las lecciones desde <a href="index.html">el recorrido de clases</a>.</noscript>','buscar.html',extra='<script src="search-index.js"></script>'))
for slug,title in [('referencia','Unidades, símbolos y constantes'),('fuentes','Fuentes y criterios de lectura'),('termico','Laboratorio térmico')]:
 f=P/(slug+'.html')
 if f.exists():(D/(slug+'.html')).write_text(shell(title,f.read_text(),slug+'.html'))
# The formula compendium uses the same reviewed TeX and notation as each lesson.
def math(tex, display=False):
 tag='div' if display else 'span'
 return '<'+tag+(' class="equation"' if display else '')+' data-tex="'+esc(tex)+'">'+esc(tex)+'</'+tag+'>'
sections=[]
for m in mods:
 groups=[]
 for p in m['pages']:
  entries=[]
  for formula in p.get('formulas',[]):
   symbols='<ul class="symbol-list">'+''.join('<li>'+math(v['latex'])+' — '+esc(v['meaning'])+'. Unidad: '+math(v['unit'])+'.</li>' for v in formula['symbols'])+'</ul>'
   entries.append('<article class="formula-entry"><h4>'+esc(formula['title'])+'</h4>'+math(formula['latex'],True)+'<p class="formula-conditions"><strong>Condiciones:</strong> '+esc(formula['conditions'])+'</p>'+symbols+'<p><a href="'+url(m,p)+'#fundamento">Ver fundamento paso a paso</a></p></article>')
  groups.append('<section class="formula-topic" id="'+m['id']+'-'+p['id']+'"><h3><a href="'+url(m,p)+'">'+esc(p['title'])+'</a></h3><div class="formula-grid">'+''.join(entries)+'</div></section>')
 sections.append('<section class="formula-module" id="'+m['id']+'" data-module="'+m['id']+'"><h2>'+esc(m['title'])+'</h2>'+''.join(groups)+'</section>')
form='<article class="lesson formula-index"><h1>Formulario de física</h1><p>Las ecuaciones, sus símbolos y las condiciones que permiten usarlas. Cada grupo enlaza con la lección que desarrolla su fundamento y sus aplicaciones.</p><div class="formula-filters"><label for="formula-module">Módulo</label><select id="formula-module"><option value="all">Todos los módulos</option>'+''.join('<option value="'+m['id']+'">'+esc(m['title'])+'</option>' for m in mods)+'</select><label for="formula-search">Buscar fórmula o significado</label><input id="formula-search" type="search" placeholder="Presión, energía interna, entropía…"><p id="formula-count" role="status"></p></div><div class="tools"><button type="button" class="secondary" data-print>Imprimir formulario visible</button></div>'+''.join(sections)+'</article><script defer src="formulario.js"></script>'
(D/'formulario.html').write_text(shell('Formulario por módulos',form,'formulario.html'))
labs='<article class="lesson"><h1>Laboratorio de física</h1><p>Explora cómo cambian las magnitudes de un sistema. Antes de mover un control, predice el resultado; después contrástalo con las ecuaciones y sus hipótesis.</p><ul class="lab-catalog"><li><h2><a href="laboratorio.html">Presión y profundidad</a></h2><p>Desciende una sonda, cambia la densidad y compara la presión absoluta con la manométrica en un depósito abierto.</p></li><li><a href="termico.html#mezcla">Calorimetría: mezcla de agua</a><p>Encuentra la temperatura de equilibrio mediante el balance de energía.</p></li><li><a href="termico.html#gas">Gas ideal: estados sobre una isoterma</a><p>Relaciona volumen y presión a temperatura constante.</p></li><li><a href="termico.html#carnot">Carnot: eficiencia y reparto de energía</a><p>Compara calor recibido, calor cedido y trabajo entre dos focos.</p></li><li><a href="termico.html#procesos">Procesos y trabajo en un diagrama p–V</a><p>Compara restricciones termodinámicas, trabajo y cambio de energía interna.</p></li><li><a href="termico.html#entropia">Entropía y equilibrio térmico</a><p>Comprueba cómo se conserva la energía mientras se genera entropía.</p></li><li><a href="termico.html#maxwell">Distribución de velocidades moleculares</a><p>Observa el efecto de la temperatura y la masa molar sobre las rapideces.</p></li></ul><p class="note">Los controles representan modelos ideales. Sus resultados solo son válidos bajo las condiciones indicadas en cada experiencia.</p><p><a href="formulario.html">Consultar el formulario por módulos</a></p></article>'
(D/'laboratorios.html').write_text(shell('Laboratorio de física',labs,'laboratorios.html'))
subprocess.run(['node',str(P/'render-math.mjs')],check=True)
print(f'Generadas {len(course_lessons)} clases completas, {len(flat)} temas de consulta, formulario y navegación.')
