from pathlib import Path
import json, html, re, subprocess, sys
P=Path(__file__).parent; D=P/'dist'
ids=['hidrostatica','calor','cinetica','entropia']; hours=[6,8,4,6]
mods=[json.loads((D/'modulos'/f'{i}.json').read_text()) for i in ids]
for m in mods:
 for page in m['pages']: page['title']=re.sub(r'^\d+\.\s*','',page['title'])
flat=[(m,p) for m in mods for p in m['pages']]
sys.path.insert(0,str(P/'content'))
from course import prepare, index_body, lesson_body
from unified import compendium, optional_body
from pedagogy import comparison_page
course_lessons, course_topics, selection = prepare(mods)
def esc(s): return html.escape(str(s),quote=True)
def url(m,p): return m['id']+'-'+p['id']+'.html'
def header(active=''):
 links=[('index.html','Clases'),('buscar.html','Buscar'),('formulario.html','Formulario'),('laboratorios.html','Laboratorio'),('referencia.html','Unidades'),('ampliaciones.html','Ampliaciones')]
 main=''.join(f'<a href="{u}"'+(' aria-current="page"' if active==u else '')+f'>{t}</a>' for u,t in links)
 classes=''.join(f'<a href="{c["url"]}"'+(' aria-current="page"' if active==c['url'] else '')+f'>Clase {c["number"]}</a>' for c in course_lessons)
 return '<header class="masthead"><div class="topline"><a class="brand" href="index.html">Cuaderno de Física<span>FS-1112 · Hidrostática y termodinámica</span></a><details class="site-menu" open><summary><span class="menu-label">Menú</span><span class="menu-close">Cerrar</span></summary><nav class="topnav" aria-label="Navegación principal">'+main+'</nav></details></div><nav class="modulebar" aria-label="Recorrido de clases">'+classes+'</nav></header>'
def shell(title,body,active='',lesson='',extra=''):
 return '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Guía de estudio FS-1112: conceptos, unidades SI y ejercicios resueltos de hidrostática y termodinámica."><title>'+esc(title)+' | Cuaderno de Física</title><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="lab-thermal.css"><script defer src="app.js"></script></head><body data-lesson="'+esc(lesson)+'"><a class="skip" href="#contenido">Saltar al contenido</a>'+header(active)+'<main id="contenido" class="wrap">'+body+'</main><footer class="footer">Guía independiente de estudio · Programa FS-1112 (abril de 2017).<br>Clases 18–25 de Canal USB · Sears–Zemansky y Douglas Figueroa como apoyo. <a href="fuentes.html">Fuentes, alcance y convenciones</a>.</footer>'+extra+'</body></html>'
# El índice temático apunta al mismo texto de las clases, nunca a un duplicado.
canonical={}
for m,p in flat:
 refs=course_topics[p['id']]
 n,anchor,_=refs[0]
 canonical[url(m,p)]=f'clase-{n}.html#{anchor}'
themes='<h1>Índice de conceptos</h1><p>Cada enlace conduce al apartado de la clase donde se explica el concepto.</p><div class="catalog">'
for m in mods:
 themes+='<section class="module"><h2>'+esc(m['title'])+'</h2><ol>'+''.join('<li><a href="'+canonical[url(m,p)]+'">'+esc(p['title'])+'</a></li>' for p in m['pages'])+'</ol></section>'
themes+='</div>'
(D/'temas.html').write_text(shell('Índice de conceptos',themes,'index.html'))
(D/'index.html').write_text(shell('Clases de Física II',index_body(course_lessons),'index.html'))
search=[]
for lesson in course_lessons:
 (D/lesson['url']).write_text(shell('Clase '+str(lesson['number'])+'. '+lesson['title'],lesson_body(lesson,course_lessons),lesson['url'],'clases/'+str(lesson['number'])))
 search.append(dict(title='Clase '+str(lesson['number'])+'. '+lesson['title'],module='Recorrido de clases',url=lesson['url'],text=re.sub('<[^>]+>',' ',lesson['html'])))
# Compatibilidad con enlaces guardados: las antiguas páginas remiten al texto único.
from bs4 import BeautifulSoup
for m,p in flat:
 target=canonical[url(m,p)]
 old=BeautifulSoup(p['html'],'html.parser')
 anchors=''.join('<span id="'+esc(i)+'"></span>' for i in dict.fromkeys(el['id'] for el in old.select('[id]')))
 body='<article class="lesson">'+anchors+'<h1>'+esc(p['title'])+'</h1><p>Esta explicación está integrada en las clases.</p><p><a href="'+target+'">Continuar en el apartado de la clase</a>.</p></article>'
 page=shell(p['title'],body)
 page=page.replace('</head>','<link rel="canonical" href="'+target+'"><meta http-equiv="refresh" content="0;url='+target+'"></head>')
 (D/url(m,p)).write_text(page)
(D/'search-index.js').write_text('window.SEARCH_INDEX='+json.dumps(search,ensure_ascii=False)+';')
(D/'buscar.html').write_text(shell('Buscar en la guía','<h1>Encuentra una idea</h1><label for="search">Buscar en todas las lecciones</label><div class="searchbox"><input id="search" type="search" placeholder="Por ejemplo: presión, entropía, calor específico" autocomplete="off"></div><p id="count" class="meta" role="status">Busca un concepto, una magnitud o una ley.</p><div id="results" class="results"></div><noscript>La búsqueda necesita JavaScript. Puedes acceder a todas las lecciones desde <a href="index.html">el recorrido de clases</a>.</noscript>','buscar.html',extra='<script src="search-index.js"></script>'))
for slug,title in [('referencia','Unidades, símbolos y constantes'),('fuentes','Fuentes y criterios de lectura'),('termico','Laboratorio térmico')]:
 f=P/(slug+'.html')
 if f.exists():(D/(slug+'.html')).write_text(shell(title,f.read_text(),slug+'.html'))
(D/'lecturas.html').write_text(shell('Lecturas de contraste',comparison_page()))
# Una selección editorial alimenta la clase y el formulario sin duplicar leyes.
sections=compendium(selection,mods)
form='<article class="lesson formula-index"><h1>Formulario del recorrido</h1><p>Relaciones seleccionadas de las clases, con símbolos, unidades y condiciones. Cada ley aparece una sola vez y enlaza con sus aplicaciones. Las formas generales y sus casos particulares se conservan cuando cumplen funciones distintas.</p><p><a href="ampliaciones.html">Consultar ampliaciones opcionales</a>. Esta selección orienta el estudio; no sustituye el alcance que indique el profesor para el examen.</p><div class="formula-filters"><label for="formula-module">Módulo</label><select id="formula-module"><option value="all">Todos los módulos</option>'+''.join('<option value="'+m['id']+'">'+esc(m['title'])+'</option>' for m in mods)+'</select><label for="formula-search">Buscar fórmula o significado</label><input id="formula-search" type="search" placeholder="Presión, energía interna, entropía…"><p id="formula-count" role="status"></p></div><div class="tools"><button type="button" class="secondary" data-print>Imprimir formulario visible</button></div>'+sections+'</article><script defer src="formulario.js"></script>'
(D/'formulario.html').write_text(shell('Formulario por módulos',form,'formulario.html'))
(D/'ampliaciones.html').write_text(shell('Ampliaciones opcionales',optional_body(selection),'ampliaciones.html'))
(D/'practice-audit.json').write_text(json.dumps({n:[{'title':g['title'],'category':g['category'],'sears':[{'number':r['number'],'page':r['page'],'pdf_page':r['pdf_page'],'section':r['section_title']} for r in g['entries']],'own':[r['id'] for r in g['own']]} for g in c['exercise_groups']] for n,c in selection['classes'].items()},ensure_ascii=False,indent=2)+'\n')
(D/'course-selection.json').write_text(json.dumps({'formulas':[{'id':f['id'],'title':f['title'],'contexts':f['contexts']} for f in selection['catalog']], 'optional':[f['title'] for f in selection['optional']], 'recommendations':{n:[r['number'] for r in c['resolved_recommendations']] for n,c in selection['classes'].items()},'legacy':canonical},ensure_ascii=False,indent=2))
labs='<article class="lesson"><h1>Laboratorio de física</h1><p>Explora cómo cambian las magnitudes de un sistema. Antes de mover un control, predice el resultado; después contrástalo con las ecuaciones y sus hipótesis.</p><ul class="lab-catalog"><li><h2><a href="laboratorio.html">Presión y profundidad</a></h2><p>Desciende una sonda, cambia la densidad y compara la presión absoluta con la manométrica en un depósito abierto.</p></li><li><a href="termico.html#mezcla">Calorimetría: mezcla de agua</a><p>Encuentra la temperatura de equilibrio mediante el balance de energía.</p></li><li><a href="termico.html#gas">Gas ideal: estados sobre una isoterma</a><p>Relaciona volumen y presión a temperatura constante.</p></li><li><a href="termico.html#carnot">Carnot: eficiencia y reparto de energía</a><p>Compara calor recibido, calor cedido y trabajo entre dos focos.</p></li><li><a href="termico.html#procesos">Procesos y trabajo en un diagrama p–V</a><p>Compara restricciones termodinámicas, trabajo y cambio de energía interna.</p></li><li><a href="termico.html#entropia">Entropía y equilibrio térmico</a><p>Comprueba cómo se conserva la energía mientras se genera entropía.</p></li><li><a href="termico.html#maxwell">Ampliación opcional: distribución de velocidades moleculares</a><p>Observa el efecto de la temperatura y la masa molar sobre las rapideces.</p></li></ul><p class="note">Los controles representan modelos ideales. Sus resultados solo son válidos bajo las condiciones indicadas en cada experiencia.</p><p><a href="formulario.html">Consultar el formulario por módulos</a></p></article>'
(D/'laboratorios.html').write_text(shell('Laboratorio de física',labs,'laboratorios.html'))
# Los enlaces internos de los fragmentos heredados llevan directamente a la clase.
for page in D.glob('*.html'):
 if page.name in canonical: continue
 doc=BeautifulSoup(page.read_text(),'html.parser')
 for link in doc.select('a[href]'):
  target=link['href'].split('#')[0]
  if target in canonical: link['href']=canonical[target]
 page.write_text(str(doc))
subprocess.run(['node' ,str(P/'render-math.mjs')],check=True)
subprocess.run([sys.executable,str(P.parent/'scripts/offline.py')],check=True)
print(f'Generadas {len(course_lessons)} clases unificadas, {len(selection["catalog"])} fórmulas y ampliaciones opcionales.')
