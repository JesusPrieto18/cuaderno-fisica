"""Desarrollos editoriales: concepto, fundamento, deducción y resultado."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent

def load_lessons():
    lessons = {}
    for path in sorted(ROOT.glob('formula-lessons-*.json')):
        for number, spec in json.loads(path.read_text())['classes'].items():
            target = lessons.setdefault(number, {})
            for key, value in spec.items():
                assert key not in target, (number, key)
                target[key] = value
    return lessons

def development(spec):
    assert all(spec.get(k) for k in ['concept', 'origin', 'steps', 'result'])
    steps = ''.join('<li>'+step+'</li>' for step in spec['steps'])
    return ('<div class="formula-development">'
            '<div class="development-concept"><h3>Concepto y utilidad</h3>'+spec['concept']+'</div>'
            '<div class="development-origin"><h3>Origen y condiciones del modelo</h3>'+spec['origin']+'</div>'
            '<div class="development-proof"><h3>Desarrollo paso a paso</h3><ol class="derivation-steps">'+steps+'</ol></div>'
            '<div class="development-result"><h3>Resultado e interpretación</h3>'+spec['result']+'</div>'
            + ('<div class="development-application"><h3>Aplicación</h3>'+spec['application']+'</div>' if spec.get('application') else '')
            + '</div>')

def self_check(number):
    path=ROOT/'openstax-checks.json'
    spec=json.loads(path.read_text())['classes'][str(number)]
    return '<section class="self-check" id="comprueba"><h2>Comprueba tu comprensión</h2><p>Pregunta conceptual de elaboración propia. Razona antes de abrir la respuesta.</p>'+spec['question']+'<details><summary>Ver razonamiento</summary>'+spec['answer']+'</details></section>'

def extra_figure(number,section):
    path=ROOT/'extra-figures.json'
    if not path.exists(): return ''
    for f in json.loads(path.read_text())['figures']:
        if f['class']==number and f['section']==section:
            url=f['file'] if f['file'].startswith('assets/') else 'assets/clases/'+f['file']
            return '<figure class="concept-figure course-figure"><a href="'+escape(url)+'" target="_blank" rel="noopener" aria-label="Ampliar figura"><img src="'+escape(url)+'" width="600" height="270" alt="'+escape(f['caption'],quote=True)+'" loading="lazy"></a><figcaption>Diagrama propio. '+escape(f['caption'])+' <a href="'+escape(url)+'" target="_blank" rel="noopener">Ampliar figura</a>.</figcaption></figure>'
    return ''

def readings(number):
    data=json.loads((ROOT/'openstax-review.json').read_text())
    titles={s['url']:s['title'] for book in data['sources'] for s in book['sections_reviewed']}
    mapping=next(item['classes'] for item in data['implementation'] if item['type']=='seleccion_por_clase')
    urls=next(item['urls'] for item in mapping if item['class_number']==number)
    return '<details class="course-sources"><summary>Lecturas de contraste en OpenStax</summary><p>Consulta estas secciones después del desarrollo de clase. Las explicaciones, preguntas y diagramas de esta guía son editoriales; estos enlaces permiten comparar enfoques.</p><ul>'+''.join('<li><a href="'+escape(url)+'">'+escape(titles[url])+'</a></li>' for url in urls)+'</ul><p><a href="lecturas.html">Qué aporta la comparación entre ambas plataformas</a>.</p></details>'

def comparison_page():
    data=json.loads((ROOT/'openstax-review.json').read_text())
    head='<article class="lesson"><h1>Lecturas de contraste: OpenStax y las clases</h1><p>Se revisaron 27 secciones de Física universitaria: hidrostática en el volumen 1 y temperatura, gases, primera ley y segunda ley en el volumen 2. La revisión abarca texto, organización, deducciones y descripciones de figuras; no es una auditoría exhaustiva de sus problemas ni una inspección visual de todas las imágenes.</p>'
    head+='<h2>Organización de la lectura</h2><p>OpenStax abre sus secciones con objetivos, desarrolla conceptos y ecuaciones y alterna ejemplos con comprobaciones de comprensión. Nuestra guía conserva el orden de las clases 18–25 y ahora explicita concepto, fundamento, deducción y resultado, con una pregunta conceptual propia al final de cada clase. Los problemas de práctica siguen los encabezados del Sears.</p>'
    head+='<h2>Qué se ha reforzado</h2><ul><li>En hidrostática: distinguir presión absoluta y manométrica y explicar de dónde sale el empuje.</li><li>En calor y gases: separar temperatura, energía interna y energía transferida; declarar las hipótesis de cada ecuación.</li><li>En primera ley: representar dos caminos entre los mismos estados y contrastar sus transferencias de calor y trabajo con un diagrama propio.</li><li>En entropía: distinguir transferencia y generación interna con otro diagrama propio, y separar el sistema del conjunto sistema–entorno.</li></ul>'
    head+='<h2>Lectura crítica</h2><p>La sección 3.1 de la traducción española de OpenStax mezcla en algunos pasajes los términos cerrado y aislado. Aquí mantenemos la distinción: un sistema cerrado no intercambia materia, pero puede intercambiar energía; un sistema aislado no intercambia ninguna de las dos. También distinguimos el trabajo contra la presión exterior del caso cuasiestático y calculamos la entropía mediante un camino reversible entre estados, aunque el proceso real sea irreversible.</p>'
    head+='<h2>Fuentes consultadas por clase</h2>'
    for number in range(18,26):head+=f'<section><h3><a href="clase-{number}.html">Clase {number}</a></h3>'+readings(number)+'</section>'
    head+='<h2>Figuras y atribución</h2><p>Los nuevos diagramas y ejercicios son de elaboración propia; no se han reproducido imágenes ni enunciados de OpenStax. Sus páginas actuales indican <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>; cualquier futura reproducción debe revisar además los créditos específicos de cada recurso. Los enlaces anteriores identifican las lecturas de William Moebs, Samuel J. Ling y Jeff Sanny, publicadas por OpenStax, Rice University.</p><p><a href="fuentes.html">Volver a fuentes y criterios de lectura</a>.</p></article>'
    return head
