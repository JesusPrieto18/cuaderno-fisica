from pathlib import Path
import json,sys,html,re
from bs4 import BeautifulSoup
P=Path(__file__).resolve().parents[1];sys.path.insert(0,str(P/'content'))
from diagrams import D as diagrams,write
from derivations import D as derivations
configs=json.loads((P/'content/section-guides.json').read_text())
sears={
'ley-cero-17-2':('Equilibrio térmico de A y B con un tercer sistema C, y después entre sí.','Figura 17.2 de Sears–Zemansky, Física universitaria, vol. 1, 12.ª ed., p. 572 (PDF 595). En el dibujo, C identifica un cuerpo; no la escala Celsius.'),
'escalas-17-7':('Comparación de las lecturas kelvin, Celsius y Fahrenheit para las mismas temperaturas.','Figura 17.7 de Sears–Zemansky, Física universitaria, vol. 1, 12.ª ed., p. 576 (PDF 599). El original redondea a grados enteros. Para calcular usa 273,15 y las conversiones exactas del texto. Los puntos de cambio de fase son referencias aproximadas a presión atmosférica.'),
'equilibrio-14-5':('Elemento de fluido y sus fuerzas: presión inferior hacia arriba, presión superior y peso hacia abajo.','Figura 14.5 de Sears–Zemansky, Física universitaria, vol. 1, 12.ª ed., p. 459 (PDF 482). El libro llama y a la altura; aquí usamos z. Su símbolo dw representa el peso de la lámina.')}
def figure(key):
 if key.startswith('sears:'):
  k=key.split(':')[1];alt,cap=sears[k];path='figuras-sears/'+k+'.png'
 else:
  alt=cap=diagrams[key][1];path='diagramas/'+key+'.svg';cap='Diagrama propio. '+cap
 dimensions={'ley-cero-17-2':(1040,450),'escalas-17-7':(510,330),'equilibrio-14-5':(480,800)}
 width,height=dimensions.get(key.split(':')[-1],(600,270))
 return f'<figure class="concept-figure"><img width="{width}" height="{height}" src="assets/{path}" alt="{html.escape(alt,quote=True)}" loading="lazy" decoding="async"><figcaption>{html.escape(cap)}</figcaption></figure>'
def frag(s):return BeautifulSoup(s,'html.parser')
def eq(t):return f'<div class="equation" data-tex="{html.escape(t,quote=True)}">{html.escape(t)}</div>'
counts=[]
for file in (P/'dist/modulos').glob('*.json'):
 m=json.loads(file.read_text())
 for p in m['pages']:
  soup=BeautifulSoup(p['html'],'html.parser');cfg=configs[p['id']]
  for old in soup.select('.concept-intro,.derivation#fundamento'):old.decompose()
  headings=[h for h in soup.find_all('h2') if not any(h.find_parent(class_=c) for c in ['exercise','sears-recommendations']) and not re.match(r'Ejercicio|Referencia|Lectura y alcance|Símbolos|Cómo se obtienen',h.get_text())]
  if len(headings)!=len(cfg):raise ValueError((p['id'],len(headings),len(cfg),[h.get_text() for h in headings]))
  for h,(key,summary) in zip(headings,cfg):
   h.insert_after(frag('<div class="concept-intro"><p class="concept-summary">'+html.escape(summary)+'</p>'+figure(key)+'</div>'))
  if p['id']=='temperatura-equilibrio-escalas':
   next(h for h in headings if h.get_text()=='De dónde salen las conversiones')['id']='fundamento'
  else:
   d=derivations[p['id']]
   body='<section class="derivation" id="fundamento"><h2>Cómo se obtienen las fórmulas, paso a paso</h2><div class="concept-intro"><p class="concept-summary">'+html.escape(d['basis'])+'</p>'+figure(cfg[-1][0])+'</div><ol>'
   for st in d['steps']:body+='<li><p>'+html.escape(st['text'])+'</p>'+eq(st['latex'])+'</li>'
   body+='</ol><p class="derivation-source">Desarrollo propio a partir de las definiciones y los principios citados en esta lección. Las condiciones indicadas son parte de cada resultado.</p></section>'
   before=soup.select_one('.exercise')
   # Hydrostatics places the exercise heading outside its exercise section.
   outside=next((h for h in soup.find_all('h2',recursive=False) if h.get_text().startswith('Ejercicio')),None)
   if outside:before=outside
   if before:before.insert_before(frag(body))
   else:soup.append(frag(body))
  p['html']=str(soup)
  counts.append({'page':m['id']+'-'+p['id'],'concept_sections':len(headings),'new_figures':len(cfg)+(p['id']!='temperatura-equilibrio-escalas'),'derivation_steps':len(derivations.get(p['id'],{}).get('steps',[]))})
 file.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
write()
(P/'qa/didactic-coverage.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n')
print('Lecciones:',len(counts),'Figuras junto a explicaciones:',sum(x['new_figures'] for x in counts),'Pasos nuevos:',sum(x['derivation_steps'] for x in counts))
# Add navigation to the exact derivation from each formula.
f=P/'build.py';s=f.read_text();s=s.replace("+'</p>'+symbols+'</article>')", "+'</p>'+symbols+'<p><a href=\"'+url(m,p)+'#fundamento\">Ver fundamento paso a paso</a></p></article>')")
f.write_text(s)
