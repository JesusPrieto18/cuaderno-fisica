"""Recorrido principal, trazable a los TXT y complementado con la guía existente."""
from pathlib import Path
from html import escape as esc
import hashlib
import json
import re
import shutil
from bs4 import BeautifulSoup
from course_math import BLOCKS, SYMBOLS
from pedagogy import load_lessons, development, self_check, extra_figure, readings
from course_diagrams import FIGURES, write as write_figures
from diagrams import D as EXISTING_FIGURES
from unified import load as load_selection, section_reference, recommendations_html

ROOT=Path(__file__).resolve().parents[1]
KNOWLEDGE=ROOT.parent/'conocimiento'
SOURCE_VIDEOS=json.loads((KNOWLEDGE/'auditoria/fuentes.json').read_text())

# Mismo orden que los apartados del TXT. Los vínculos sirven para ampliar,
# nunca para reemplazar el cuerpo de una explicación recuperada.
SECTIONS={
18:[('fluido',['fluidos-y-densidad']),('presion',['presion-y-equilibrio-hidrostatico']),
    ('columna',['presion-y-equilibrio-hidrostatico']),('atmosfera',['presion-y-equilibrio-hidrostatico']),
    ('capas',['manometros']),('empuje',['pascal-y-prensa-hidraulica','arquimedes-y-peso-aparente'])],
19:[('flotacion',['flotacion-y-carga']),('iceberg',['flotacion-y-carga']),
    ('bloque-dos-liquidos',['arquimedes-y-peso-aparente']),('varilla',['flotacion-y-carga']),
    ('hielo-moneda',['flotacion-y-carga'])],
20:[('termometro-gas',['temperatura-equilibrio-escalas']),('conversion',['temperatura-equilibrio-escalas']),
    ('moles',['gas-ideal-mol-avogadro']),('isoterma',['trabajo-pv-trayectoria']),
    ('impacto',['modelo-molecular-presion'])],
21:[('dilatacion',['gas-ideal-mol-avogadro']),('piston',['trabajo-pv-trayectoria']),
    ('rms',['temperatura-rapidez-rms']),('joule',['calor-capacidad-equivalente']),
    ('fase',['calorimetria-cambios-fase'])],
22:[('modos',['equiparticion-grados-libertad']),('energia',['primera-ley-signos','capacidades-calorificas']),
    ('expansion-libre',['procesos-termodinamicos']),('rutas',['trabajo-pv-trayectoria']),
    ('adiabatica',['procesos-termodinamicos','limites-y-aplicaciones'])],
23:[('reversibilidad',['direccion-y-reversibilidad']),('motor',['enunciados-y-maquinas','refrigeradores-y-bombas']),
    ('carnot',['carnot-y-limites']),('refrigerador',['enunciados-y-maquinas']),
    ('eficiencia',['carnot-y-limites'])],
24:[('entropia',['calcular-entropia']),('entorno',['balances-y-desigualdad']),
    ('expansion-libre',['calcular-entropia']),('motor',['balances-y-desigualdad']),
    ('calorimetria',['calcular-entropia','balances-y-desigualdad'])],
25:[('caminos-clase25',['procesos-termodinamicos']),('caminos-clase25',['trabajo-pv-trayectoria']),
    ('caminos-clase25',['primera-ley-signos']),('restricciones',['procesos-termodinamicos']),
    ('dos-camaras',['procesos-termodinamicos']),('dos-camaras',['balances-y-desigualdad'])],
}

EXERCISES={18:'manometros',19:'flotacion-y-carga',20:'gas-ideal-mol-avogadro',
           21:'calorimetria-cambios-fase',22:'primera-ley-signos',23:'carnot-y-limites',
           24:'balances-y-desigualdad',25:'procesos-termodinamicos'}
LABS={18:('laboratorio.html','Presión y profundidad'),19:('laboratorio.html','Comparar densidades y presión'),
      20:('termico.html#gas','Estados sobre una isoterma'),21:('termico.html#mezcla','Mezcla y equilibrio térmico'),
      22:('termico.html#procesos','Procesos y trabajo'),23:('termico.html#carnot','Motor de Carnot'),
      24:('termico.html#entropia','Entropía del sistema y del entorno'),25:('termico.html#procesos','Comparar procesos')}
BRIDGE_AFTER={20:1,21:1,25:3}
BRIDGE_FIGURE={20:'dilatacion',21:'isotropia',25:'ciclo-inferido'}
TRANSITIONS={
18:'Primero distinguimos fluido, densidad y presión. Después deducimos el equilibrio hidrostático y lo aplicamos a atmósfera, manómetros, Pascal y Arquímedes.',
19:'Partimos del balance entre peso y empuje. Lo aplicamos a flotación, densidades desconocidas, pequeñas oscilaciones y cambios del nivel del agua.',
20:'Pasamos de medir temperatura a describir un gas. Introducimos moles y ecuación de estado antes del trabajo isotérmico y de la explicación molecular de la presión.',
21:'Retomamos dilatación, gas ideal y trabajo; relacionamos después temperatura y movimiento molecular. Con esa base distinguimos calor, capacidad calorífica y cambios de fase.',
22:'Los grados de libertad permiten interpretar las capacidades molares. La primera ley organiza después los signos, los caminos y las restricciones de cada proceso.',
23:'La conservación de energía no decide por sí sola qué puede ocurrir. Estudiamos reversibilidad, balances de máquinas, Carnot y los enunciados de la segunda ley.',
24:'A partir de los ciclos reversibles construimos la entropía como función de estado. Luego distinguimos sistema y entorno y aplicamos el balance a expansión libre, máquinas y contacto térmico.',
25:'Reunimos estados, trayectorias, energía y entropía. Comparamos dos caminos, desarrollamos un ciclo editorial bajo hipótesis explícitas y resolvemos el sistema de dos cámaras.',
}


def tex(value, source=None, display=False):
    tag='div' if display else 'span'
    attrs=(' class="equation"' if display else '')+f' data-tex="{esc(value,quote=True)}"'
    if source is not None: attrs+=f' data-source-text="{esc(source,quote=True)}"'
    return f'<{tag}{attrs}>{esc(value)}</{tag}>'


TOKEN=re.compile(r'<v(?:_[xyz])?²>|<v>²|\b(?:rho|alpha|beta|gamma|theta|omega|eta|pi|Delta|delta)\b|\b[A-Za-z]+_[A-Za-z0-9]+(?:,[A-Za-z]+)?')


def inline(value):
    def replace(match):
        token=match.group()
        if token in SYMBOLS: expression=SYMBOLS[token]
        else:
            base,sub=token.split('_',1)
            base=SYMBOLS.get(base,base)
            expression=base+'_{'+(sub if len(sub)==1 or sub in ['V,m','p,m','Af','Bf','AB','BC','CA','rms'] else r'\mathrm{'+sub+'}')+'}'
        return tex(expression,token)
    pieces=[];position=0
    for match in TOKEN.finditer(value):
        pieces.extend([esc(value[position:match.start()]),replace(match)]);position=match.end()
    pieces.append(esc(value[position:]))
    return ''.join(pieces)


def figure(key):
    if key in FIGURES: caption=FIGURES[key][1]; folder='clases'
    else: caption=EXISTING_FIGURES[key][1]; folder='diagramas'
    return f'<figure class="concept-figure course-figure"><a href="assets/{folder}/{key}.svg" target="_blank" rel="noopener" aria-label="Ampliar figura"><img src="assets/{folder}/{key}.svg" width="600" height="270" alt="{esc(caption,quote=True)}" loading="lazy" decoding="async"></a><figcaption>Diagrama propio. {esc(caption)} <a href="assets/{folder}/{key}.svg" target="_blank" rel="noopener">Ampliar figura</a>.</figcaption></figure>'


def paragraphs(text, prefix, expected):
    rendered=[]
    for index,block in enumerate(text.split('\n\n')):
        key=f'{prefix}:{index}'
        attrs=f' data-source-block="{key}"'
        if key in BLOCKS:
            assert expected[key]==block, f'El bloque {key} cambió: revisar su traducción matemática.'
            content=f'<div class="source-equations"{attrs} data-source-text="{esc(block,quote=True)}">'+''.join(tex(t,display=True) for t in BLOCKS[key])+'</div>'
        elif block.startswith('  '):
            # El listado de trayectorias del ejemplo inferido es texto, no una ecuación.
            assert key=='r25:6', f'Falta traducción matemática explícita: {key}'
            content=f'<ul{attrs} data-source-text="{esc(block,quote=True)}">'+''.join('<li>'+inline(line.strip())+'</li>' for line in block.splitlines())+'</ul>'
        else:
            first,sep,rest=block.partition('\n')
            if sep and (first.isupper() or re.match(r'^\d+\. [A-ZÁÉÍÓÚ]',first)):
                content=f'<div{attrs}><h3>{esc(first)}</h3><p>{inline(rest)}</p></div>'
            else:content=f'<p{attrs}>'+inline(block)+'</p>'
        rendered.append(content)
    return rendered


def references(refs):
    content=[]
    for ref in refs:
        parts=[float(x) for x in ref['start'].split(':')]
        seconds=int(sum(value*60**i for i,value in enumerate(reversed(parts))))
        video=next(v for v in SOURCE_VIDEOS if v['video_id']==ref['video_id'])
        label=f'Clase {video["class_number"]}, parte {video["part"]}: {ref["start"]}–{ref["end"]}'
        content.append(f'<li><a href="https://www.youtube.com/watch?v={ref["video_id"]}&amp;t={seconds}">{esc(label)}</a>'+((': '+esc(ref['observation'])) if 'observation' in ref else '')+'</li>')
    return '<details class="course-sources"><summary>Consultar los fragmentos de apoyo</summary><ul>'+''.join(content)+'</ul></details>'


def imported_exercise(number,topic):
    soup=BeautifulSoup(topic['html'],'html.parser')
    exercise=soup.select_one('.exercise')
    assert exercise is not None
    # Los ejercicios heredados también muestran sus relaciones en cuadros.
    # Un span de presentación block conserva HTML válido dentro de p o li.
    for element in exercise.select('span[data-tex]'):
        following=element.next_sibling
        if isinstance(following,str) and re.match(r'^\s*=\s*3R/2',following):
            element['data-tex']+=r'=\frac{3}{2}R'
            following.replace_with(re.sub(r'^\s*=\s*3R/2','',following))
        if re.search(r'[=<>]|\\(?:approx|int|propto|leq|geq)',element['data-tex']):
            element['class']=['equation']
    # Las recomendaciones y los enlaces continúan apuntando a las páginas de consulta;
    # únicamente los identificadores internos del fragmento se renombran.
    renames={element['id']:f'practica-{number}-{element["id"]}' for element in exercise.select('[id]')}
    if exercise.get('id'):renames[exercise['id']]=f'practica-{number}-{exercise["id"]}'
    for element in [exercise,*exercise.find_all(True)]:
        if element.get('id') in renames:element['id']=renames[element['id']]
        if element.get('href','').startswith('#'):
            anchor=element['href'][1:]
            element['href']='#'+renames[anchor] if anchor in renames else topic['url']+'#'+anchor
        for attr in ['aria-labelledby','aria-describedby']:
            if element.has_attr(attr):element[attr]=' '.join(renames.get(i,i) for i in element[attr].split())
    for heading in exercise.find_all(['h2','h3']):heading.name='h3'
    return '<section class="course-practice" id="practica"><h2>Ejercicio resuelto</h2><p>Ejercicio de aplicación de lo estudiado. Intenta resolverlo antes de abrir la respuesta.</p><div data-complement-source="'+topic['url']+'">'+str(exercise)+'</div></section>'


def prepare(modules):
    data=json.loads((KNOWLEDGE/'base-conocimiento.json').read_text())
    expected=json.loads((ROOT/'content/course-math-sources.json').read_text())
    write_figures()
    selection=load_selection(modules)
    developments=load_lessons()
    topics={p['id']:{**p,'title':re.sub(r'^\d+\.\s*','',p['title']),'module':m['id'],'url':m['id']+'-'+p['id']+'.html'} for m in modules for p in m['pages']}
    reverse={key:[] for key in topics}
    lessons=[];report=[]
    reconstructions={r['class_number']:r for r in data['reconstructions']}
    for number in range(18,26):
        source=data['knowledge'][str(number)]
        assert len(source['sections'])==len(SECTIONS[number])
        body=[];toc=[]
        for index,(item,(fig,links)) in enumerate(zip(source['sections'],SECTIONS[number])):
            anchor=f'apartado-{index+1}'
            title=item['title']
            toc.append((anchor,title))
            blocks=paragraphs(item['text'],f'{number}:{index}',expected)
            content=f'<section class="course-section" id="{anchor}" data-knowledge-section="{number}:{index}"><h2>{esc(title)}</h2>'
            content+=development(developments[str(number)]['sections'][str(index+1)])+(extra_figure(number,index+1) or figure(fig))+section_reference(selection,number,index+1)
            if item['review']:content+='<p class="editorial-note"><strong>Alcance de esta explicación:</strong> '+esc(item['review'])+'</p>'
            content+=references(item['references'])+'</section>'
            body.append(content)
            report.append({'class':number,'section':index,'title':title,'url':f'clase-{number}.html#{anchor}',
                           'source':'conocimiento/clases/clase-'+str(number)+'.txt',
                           'text_sha256':hashlib.sha256(item['text'].encode()).hexdigest(),
                           'figure':fig,'complementary_topics':links,'paragraphs':len(blocks)})
            for link in links:reverse[link].append((number,anchor,title))
            if BRIDGE_AFTER.get(number)==index:
                bridge=reconstructions[number]
                toc.append(('reconstruccion','Desarrollo editorial: '+bridge['title']))
                content='<details class="course-section inferred-section" id="reconstruccion" data-reconstruction="'+bridge['missing_video_id']+'"><summary>Desarrollo editorial inferido: '+esc(bridge['title'])+'</summary>'
                content+='<p class="editorial-note"><strong>Reconstrucción didáctica inferida.</strong> '+esc(bridge['confidence'])+' Se apoya en las partes disponibles; no es una transcripción del video ausente.</p>'
                content+=development(developments[str(number)]['reconstruction'])+figure(BRIDGE_FIGURE[number])+references(bridge['evidence'])+'</details>'
                body.append(content)
        body.append(self_check(number))
        toc.append(('comprueba','Comprueba tu comprensión'))
        body.append(imported_exercise(number,topics[EXERCISES[number]]))
        toc.append(('practica','Ejercicio resuelto'))
        body.append(readings(number))
        body.append(recommendations_html(selection,number))
        toc.append(('ejercicios-sears','Práctica de Sears'))
        lab,title=LABS[number]
        body.append(f'<p class="course-links"><a href="{lab}">Laboratorio: {esc(title)}</a> · <a href="formulario.html">Consultar el formulario</a></p>')
        lessons.append({'number':number,'title':source['title'],'intro':TRANSITIONS[number],
                        'url':f'clase-{number}.html','html':''.join(body),'toc':toc,
                        'coverage':next(c for c in data['classes'] if c['class_number']==number)})
    download=ROOT/'dist/textos';download.mkdir(exist_ok=True)
    for folder in ['clases','reconstrucciones']:
        (download/folder).mkdir(exist_ok=True)
        for file in (KNOWLEDGE/folder).glob('*.txt'):shutil.copy2(file,download/folder/file.name)
    shutil.copy2(KNOWLEDGE/'clases-fisica-textos.zip',download/'clases-fisica-textos.zip')
    (ROOT/'qa/course-coverage.json').write_text(json.dumps({'sections':report,'inferred_parts':3,'classes':8,'new_figures':len(FIGURES),'source_priority':'Clases; reconstrucciones identificadas; guía y libros como complemento'},ensure_ascii=False,indent=2)+'\n')
    return lessons,reverse,selection


def index_body(lessons):
    intro='<section class="course-intro"><h1>Física II, en el orden de las clases</h1><p>De los fluidos a la entropía: sigue las explicaciones, deducciones y problemas de las clases 18 a 25. Cada clase integra explicaciones, deducciones, símbolos y ejercicios en una única lectura. Las ampliaciones se consultan por separado.</p><div class="actions"><a class="button" href="clase-18.html">Comenzar la clase 18</a><a class="button secondary" href="formulario.html">Consultar el formulario</a></div></section>'
    intro+='<section aria-labelledby="recorrido"><h2 id="recorrido">Recorrido de estudio</h2><p>Avanza por las clases para seguir el hilo de la explicación. Los repasos recuperan ideas anteriores antes de introducir la siguiente.</p><p data-progress-text data-progress-scope="clases/" class="meta" aria-live="polite"></p><progress class="progress" data-progress data-progress-scope="clases/" data-total="8" max="8" value="0" aria-label="Clases estudiadas"></progress><p class="meta">El progreso se guarda en este navegador.</p><ol class="course-list" start="18">'
    for lesson in lessons:
        n=lesson['number']
        intro+=f'<li><div><h3><a href="{lesson["url"]}">Clase {n}. {esc(lesson["title"])}</a></h3><p>{esc(lesson["intro"])}</p></div><ol class="course-outline">'+''.join(f'<li><a href="{lesson["url"]}#{anchor}">{esc(title)}</a></li>' for anchor,title in lesson['toc'] if anchor not in ['practica','reconstruccion','ejercicios-sears','comprueba'])+'</ol></li>'
    return intro+'</ol></section><section class="course-downloads"><h2>Estudiar sin conexión</h2><p><a class="button" href="cuaderno-fisica-sin-conexion.zip" download>Descargar la plataforma completa</a></p><p>Descomprime el ZIP y abre index.html. Incluye las clases, el formulario y los laboratorios; los enlaces a videos requieren conexión. Los TXT siguientes son los textos fuente, anteriores a la integración de aclaraciones y práctica.</p><p>Las explicaciones de los TXT están integradas en cada clase. Puedes descargar su edición para estudiar sin conexión. Las partes sin subtítulos incluyen desarrollos editoriales identificados como inferencias.</p><p><a href="textos/clases-fisica-textos.zip" download>Descargar los textos de las ocho clases</a> · <a href="fuentes.html">Consultar fuentes y alcance</a> · <a href="ampliaciones.html">Ampliaciones opcionales</a></p></section>'


def lesson_body(lesson,lessons):
    number=lesson['number']; c=lesson['coverage']
    side='<aside class="sidebar course-sidebar"><details open><summary>En esta clase</summary><nav aria-label="Apartados de la clase"><ol>'+''.join(f'<li><a href="#{anchor}">{esc(title)}</a></li>' for anchor,title in lesson['toc'])+'</ol></nav></details><p><a href="index.html#recorrido">Todas las clases</a></p><p><a href="formulario.html">Formulario</a></p><p><a href="ampliaciones.html">Ampliaciones opcionales</a></p></aside>'
    head=f'<h1>Clase {number}. {esc(lesson["title"])}</h1><p class="course-lead">{esc(lesson["intro"])}</p>'
    head+=f'<p class="course-download"><a href="textos/clases/clase-{number}.txt" download>Descargar TXT fuente</a> <a href="#practica">Ir a la práctica</a></p>'
    if c['missing_video_ids']:
        head+='<p class="editorial-note">Esta clase conserva '+str(c['parts_available'])+' de '+str(c['parts_expected'])+' partes con subtítulos. El <a href="#reconstruccion">desarrollo inferido de la parte 2</a> aparece junto a los conceptos que completa.</p>'
    controls='<div class="tools"><button data-complete aria-pressed="false">Marcar como estudiada</button><button class="secondary" data-expand>Mostrar respuestas y fuentes</button><button class="secondary" data-print>Imprimir clase</button></div><p data-storage role="status" class="meta"></p>'
    nav='<nav class="pager" aria-label="Recorrido de clases">'
    if number>18:nav+=f'<a href="clase-{number-1}.html">Anterior: clase {number-1}</a>'
    else:nav+='<a href="index.html">Ver el recorrido</a>'
    if number<25:nav+=f'<a href="clase-{number+1}.html">Siguiente: clase {number+1}</a>'
    else:nav+='<a href="index.html#recorrido">Volver al recorrido completo</a>'
    return '<div class="study-layout">'+side+'<article class="lesson course-lesson">'+head+lesson['html']+controls+nav+'</nav></article></div>'
