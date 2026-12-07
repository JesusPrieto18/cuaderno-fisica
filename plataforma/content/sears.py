"""Inventario por encabezado del libro y asignación sin repeticiones."""
from pathlib import Path
from html import escape
import json

ROOT=Path(__file__).resolve().parent

def assign(classes):
    inventory={}
    for path in sorted(ROOT.glob('sears-inventory-*.json')):
        for chapter in json.loads(path.read_text())['chapters']:
            for section in chapter['sections']:
                for exercise in section['exercises']:
                    assert exercise['number'] not in inventory
                    inventory[exercise['number']]=exercise
    plans={}
    for path in sorted(ROOT.glob('sears-plan-*.json')):
        plans.update(json.loads(path.read_text())['classes'])
    assert set(plans)==set(classes), 'Falta asignación de práctica'
    supplements={}
    for path in sorted(ROOT.glob('practice-own-*.json')):
        for number,spec in json.loads(path.read_text())['classes'].items():
            assert number not in supplements, number
            supplements[number]=spec['groups']
    used=set(); own_ids=set()
    for number,spec in classes.items():
        groups=[]; resolved=[]
        for group in plans[number]['groups']:
            entries=[]
            for key in group['numbers']:
                assert key not in used, 'Ejercicio repetido entre clases: '+key
                used.add(key)
                rec=inventory[key]
                assert rec['category']==group['category'], (key,group['category'])
                entries.append(rec);resolved.append(rec)
            own=supplements.get(number,{}).get(group['title'],[])
            for item in own:
                assert item['id'] not in own_ids, item['id']
                own_ids.add(item['id'])
                assert item['statement'] and item['solution']
            assert len(entries)+len(own)>=10, f'Falta completar práctica de {number}: {group["title"]}'
            groups.append({**group,'entries':entries,'own':own})
        spec['exercise_groups']=groups
        spec['resolved_recommendations']=resolved

def render(selection,number):
    groups=selection['classes'][str(number)]['exercise_groups']
    content='<section class="sears-recommendations" id="ejercicios-sears"><h2>Práctica por temas y problemas generales</h2>'
    content+='<p>Sears y Zemansky, Física universitaria, volumen 1, 12.ª edición. Las páginas indicadas son las impresas. Cada número se asigna a una sola clase.</p>'
    content+='<p><strong>Cómo está organizado el libro:</strong> «Preguntas para análisis» contiene cuestiones conceptuales con prefijo P; «Ejercicios» se divide por secciones; «Problemas» reúne aplicaciones generales; «Problemas de desafío» es otra sección. Las preguntas P y los desafíos no se cuentan como ejercicios específicos ni como problemas generales.</p>'
    for i,group in enumerate(groups,1):
        entries=group['entries'];own=group['own'];kind='Ejercicios por tema' if group['category']=='section' else 'Problemas generales'
        content+=f'<section class="exercise-group" id="practica-grupo-{i}" data-category="{group["category"]}"><h3>{escape(group["title"])}</h3><p>{kind} · {len(entries)} recomendaciones del Sears'+(f' + {len(own)} ejercicios propios resueltos' if own else '')+'.</p>'
        if len(entries)<10:
            content+='<p class="editorial-note">'+escape(group.get('note','La sección del libro tiene '+str(group.get('available',len(entries)))+' ejercicios disponibles.').split(' Reserva:')[0])+' El mínimo se completa con ejercicios de elaboración propia, identificados abajo y con solución; no son enunciados del Sears.</p>'
        elif group.get('note'):
            content+='<p>'+escape(group['note'])+'</p>'
        source_sections={}
        for r in entries:source_sections.setdefault(r['section_title'],[]).append(r)
        for heading,refs in source_sections.items():
            content+='<h4>'+escape(heading)+'</h4><ol class="recommendations">'
            for r in refs:
                content+=f'<li data-exercise="{escape(r["number"])}" data-category="{r["category"]}"><strong>Sears {escape(r["number"])}</strong> · p. {r["page"]}<p>{escape(r["focus"])}</p></li>'
            content+='</ol>'
        if own:
            content+='<h4>Para completar la práctica · elaboración propia</h4>'
            for item in own:
                content+=f'<article class="own-exercise" id="{escape(item["id"])}" data-own-exercise="{escape(item["id"])}"><h4>{escape(item["title"])}</h4><p class="meta">Ejercicio propio · no pertenece al problemario de Sears.</p>'+item['statement']+'<details><summary>Ver solución razonada</summary>'+item['solution']+'</details></article>'
        content+='</section>'
    return content+'</section>'
