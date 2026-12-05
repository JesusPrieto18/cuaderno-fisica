"""Selección editorial compartida por clases, práctica y formulario.

No infiere exclusiones del examen. El material no seleccionado se conserva
en las fuentes; las ampliaciones identificadas tienen una consulta separada.
"""
from pathlib import Path
from html import escape
import json
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]

def math(value, display=False):
    tag = 'div' if display else 'span'
    return f'<{tag}' + (' class="equation"' if display else '') + f' data-tex="{escape(value, quote=True)}">{escape(value)}</{tag}>'

def slug(value):
    return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', value).encode('ascii', 'ignore').decode().lower()).strip('-')

# Distintas presentaciones de la misma ley comparten una entrada de consulta.
ALIASES = [
    ['Primera ley', 'Primera ley y diferencias de estado', 'Primera ley diferencial e integral', 'Forma diferencial e integral'],
    ['Ecuación de estado', 'Ecuación de estado ideal'],
    ['Adiabática reversible', 'Adiabáticas reversibles', 'Potencias adiabáticas'],
    ['Integral isotérmica', 'Integral de una isoterma ideal', 'Isoterma reversible'],
    ['Trabajo isobárico'],
    ['Trabajo de un ciclo', 'Trabajo de un ciclo cuasiestático'],
    ['Temperatura de equilibrio', 'Equilibrio de dos bloques', 'Equilibrio sin transiciones'],
]

OPTIONAL = {
    'Distribución de Maxwell', 'Tres rapideces características', 'Momentos y probabilidades',
    'Demostración gaussiana de equipartición', 'Factor de compresibilidad',
    'Criterios energéticos de activación', 'Balance de volumen de control',
    'Equilibrio y estabilidad angular local', 'Adiabática con capacidad variable',
}

def load(modules):
    topics = {p['id']: {**p, 'module': m['id']} for m in modules for p in m['pages']}
    classes = {}
    for path in sorted((ROOT / 'content').glob('unified-*.json')):
        for number, spec in json.loads(path.read_text())['classes'].items():
            assert number not in classes, number
            classes[number] = spec
    assert set(classes) == {str(n) for n in range(18, 26)}, 'Falta selección editorial de una clase'
    catalog = []; seen = {}; selected = {}; optional = []
    for number in range(18, 26):
        spec = classes[str(number)]
        for item in spec['formulas']:
            if 'formula' in item:
                formula = dict(item['formula']); module = {18:'hidrostatica',19:'hidrostatica',20:'cinetica',21:'calor',22:'calor',23:'entropia',24:'entropia',25:'entropia'}[number]
            else:
                topic = topics[item['topic']]
                formula = dict(next(f for f in topic['formulas'] if f['title'] == item['title']))
                module = topic['module']
            assert formula['title'] not in OPTIONAL, formula['title']
            key = next((group[0] for group in ALIASES if formula['title'] in group), formula['title'])
            where = {'class':number, 'section':item['section'], 'url':f'clase-{number}.html#apartado-{item["section"]}'}
            if key not in seen:
                formula.update(id='formula-'+slug(formula['title']), module=module, contexts=[])
                seen[key] = formula; catalog.append(formula)
            entry = seen[key]
            if where not in entry['contexts']: entry['contexts'].append(where)
            selected.setdefault((number,item['section']), []).append(entry)
        unique = {}
        for ref in spec['recommendations']:
            rec = next(r for r in topics[ref['topic']]['recommendations'] if r['number'] == ref['number'])
            unique.setdefault(rec['number'], dict(rec))
        assert len(unique) >= 10, f'Clase {number}: faltan recomendaciones únicas'
        def difficulty(rec):
            focus=rec['focus'].lower()
            return 0 if 'básico' in focus else (2 if any(w in focus for w in ['avanzado','reto','integrador']) else 1)
        spec['resolved_recommendations'] = sorted(unique.values(), key=difficulty)
    for topic in topics.values():
        for f in topic['formulas']:
            if f['title'] in OPTIONAL:
                optional.append({**f, 'id':'ampliacion-'+slug(f['title']), 'module':topic['module']})
    assert len({f['id'] for f in catalog}) == len(catalog), 'Identificadores de fórmula repetidos'
    return {'classes':classes, 'catalog':catalog, 'selected':selected, 'optional':optional}

def symbols_html(formula):
    return '<ul class="symbol-list">'+''.join('<li>'+math(s['latex'])+' — '+escape(s['meaning'])+'. Unidad: '+math(s['unit'])+'.</li>' for s in formula['symbols'])+'</ul>'

def entry_html(formula, optional=False):
    links = '' if optional else '<p>'+ ' · '.join(f'<a href="{c["url"]}">Clase {c["class"]}: explicación y aplicación</a>' for c in formula['contexts'])+'</p>'
    return f'<article class="formula-entry" id="{formula["id"]}"><h4>'+escape(formula['title'])+'</h4>'+math(formula['latex'], True)+'<p class="formula-conditions"><strong>Condiciones:</strong> '+escape(formula['conditions'])+'</p>'+symbols_html(formula)+links+'</article>'

def section_reference(selection, number, section):
    formulas = selection['selected'].get((number,section), [])
    if not formulas: return ''
    items = ''.join(f'<li><a href="formulario.html#{f["id"]}">{escape(f["title"])}</a></li>' for f in formulas)
    symbols = {}; conditions = []
    for formula in formulas:
        for s in formula['symbols']: symbols.setdefault((s['latex'],s['meaning'],s['unit']), s)
        conditions.append('<li>'+escape(formula['title'])+': '+escape(formula['conditions'])+'</li>')
    return '<details class="section-reference"><summary>Símbolos, unidades y condiciones de este apartado</summary>'+symbols_html({'symbols':list(symbols.values())})+'<ul>'+''.join(conditions)+'</ul><p>Relaciones en el formulario:</p><ul>'+items+'</ul></details>'

def recommendations_html(selection, number):
    recs = selection['classes'][str(number)]['resolved_recommendations']
    items=[]
    for r in recs:
        focus=r['focus']
        difficulty = 'Básico' if 'básico' in focus.lower() else ('Avanzado' if any(w in focus.lower() for w in ['avanzado','reto','integrador']) else 'Aplicación')
        items.append(f'<li data-exercise="{escape(r["number"])}"><strong>Sears {escape(r["number"])}</strong> · p. {r["page"]} · {difficulty}<p>{escape(focus)}</p></li>')
    return '<section class="sears-recommendations" id="ejercicios-sears"><h2>Práctica recomendada de Sears</h2><p>Física universitaria, volumen 1, 12.ª edición. Numeración y páginas impresas de la edición consultada. Resuelve primero los ejercicios directos y luego los que combinan ideas; son recomendaciones de estudio, no una lista confirmada del examen.</p><ol class="recommendations">'+''.join(items)+'</ol></section>'

def compendium(selection, modules):
    sections=[]
    for module in modules:
        formulas=[f for f in selection['catalog'] if f['module']==module['id']]
        if not formulas: continue
        sections.append(f'<section class="formula-module" id="{module["id"]}" data-module="{module["id"]}"><h2>{escape(module["title"])}</h2><section class="formula-topic"><h3>Relaciones del recorrido de clases</h3><div class="formula-grid">'+''.join(entry_html(f) for f in formulas)+'</div></section></section>')
    return ''.join(sections)

def optional_body(selection):
    intro='<article class="lesson formula-index"><h1>Ampliaciones opcionales</h1><p>Estas relaciones permiten profundizar más allá del recorrido principal. No se consideran excluidas del examen: todavía no contamos con una delimitación del profesor. Antes de estudiarlas, completa las <a href="index.html">clases 18–25</a>.</p><p>El recorrido principal conserva las deducciones y los problemas identificados en las clases. El <a href="formulario.html">formulario principal</a> reúne sus relaciones seleccionadas.</p>'
    return intro+'<div class="formula-grid">'+''.join(entry_html(f, True) for f in selection['optional'])+'</div><p><a href="termico.html#maxwell">Explorar la distribución de Maxwell en el laboratorio opcional</a>.</p></article>'
