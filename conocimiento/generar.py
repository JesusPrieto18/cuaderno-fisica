#!/usr/bin/env python3
"""Construye TXT por clase y corpus trazable a partir de los VTT locales."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import zipfile

from editorial import CLASSES, EXTERNAL_REFERENCES
from reconstrucciones import RECONSTRUCTIONS, LABEL, render

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
SUBS = PROJECT / 'subtitulos'
spec = importlib.util.spec_from_file_location('descarga', SUBS / 'descargar-todos.py')
download = importlib.util.module_from_spec(spec)
spec.loader.exec_module(download)

# Solo sustituciones terminológicas de alta confianza en este corpus de física.
# Las ecuaciones no se reconstruyen mediante reemplazos de letras aisladas.
RULES = [
    ('sonidos', r'\[(?:Música|Aplausos|Risas)\]', ''),
    ('Avogadro', r'\b(?:abogadro|avogadro|número de abogados)\b',
     lambda m: 'número de Avogadro' if 'número' in m[0].lower() else 'Avogadro'),
    ('Clausius', r'\b(?:claudius|clausius)\b', 'Clausius'),
    ('Boltzmann', r'\b(?:boltzman[n]?|wsman)\b', 'Boltzmann'),
    ('Carnot', r'\b((?:ciclo|ciclos|máquina|máquinas|motor|motores) de )'
     r'(?:carnot|carnó|carno|carn|carne|carnaval|kart no|kart|carn no)\b', lambda m: m[1] + 'Carnot'),
    ('adiabático', r'\ba diab[áé]tic([ao]s?)\b', lambda m: 'adiabátic' + m[1]),
    ('diatómico', r'\b(?:bi ?atómic|bi ?atomic|biat cómic)([ao]s?)\b', lambda m: 'diatómic' + m[1]),
    ('hidrostática', r'\bhidroestática\b', 'hidrostática'),
    ('inmiscible', r'\bno misibles?\b', lambda m: 'inmiscibles' if m[0].endswith('s') else 'inmiscible'),
    ('miscible', r'\bmisibles?\b', lambda m: 'miscibles' if m[0].endswith('s') else 'miscible'),
    ('centímetro cúbico', r'\bcím (?:cbico|cúbico)\b', 'centímetro cúbico'),
    ('repetición funcional', r'\b(de|la|el|los|las|un|una|en|con|por|para|que|y)(?:\s+\1)+\b', lambda m: m[1]),
    ('muletillas', r'\b(?:ehm?|mmm|okay|ok)\b[,;]?', ''),
]

# Recortes exclusivamente administrativos identificados por sus tiempos. Se
# conserva el VTT original y el listado exacto de líneas excluidas en el registro.
OMIT = {
    '53pcFWQnq5g': [(0, 173.120, 'Avisos de examen y organización docente')],
    'f0c_x9KP0ng': [(1758.320, 99999, 'Selección de ejercicios y avisos tras finalizar la explicación')],
    'R_jrmBTSlK4': [(0, 82.960, 'Avisos de revisión del examen; se conserva la pregunta técnica final')],
    'HpmMt_jxrYc': [(1469.639, 99999, 'Despedida y agradecimientos')],
}

PAGE_MAP = {
18: {'hidrostatica': ['fluidos-y-densidad','presion-y-equilibrio-hidrostatico','manometros',
                     'pascal-y-prensa-hidraulica','arquimedes-y-peso-aparente']},
19: {'hidrostatica': ['flotacion-y-carga','arquimedes-y-peso-aparente']},
20: {'calor': ['temperatura-equilibrio-escalas','trabajo-pv-trayectoria'],
     'cinetica': ['gas-ideal-mol-avogadro','modelo-molecular-presion','temperatura-rapidez-rms']},
21: {'calor': ['calor-capacidad-equivalente','calorimetria-cambios-fase'],
     'cinetica': ['temperatura-rapidez-rms','limites-y-aplicaciones']},
22: {'calor': ['primera-ley-signos','procesos-termodinamicos','trabajo-pv-trayectoria'],
     'cinetica': ['equiparticion-grados-libertad','capacidades-calorificas']},
23: {'entropia': ['direccion-y-reversibilidad','enunciados-y-maquinas','refrigeradores-y-bombas','carnot-y-limites']},
24: {'entropia': ['calcular-entropia','balances-y-desigualdad']},
25: {'calor': ['procesos-termodinamicos','primera-ley-signos'],
     'entropia': ['calcular-entropia','balances-y-desigualdad']},
}


def stamp(value):
    hours, rem = divmod(int(value), 3600)
    minutes, seconds = divmod(rem, 60)
    return f'{hours:02d}:{minutes:02d}:{seconds:02d}'


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    for folder in ['clases', 'transcripciones', 'auditoria', 'reconstrucciones']:
        (ROOT / folder).mkdir(exist_ok=True)
    index = json.loads((SUBS / 'indice.json').read_text())
    grouped = defaultdict(list)
    for video in index['videos']:
        details = download.classify(video['title'])
        if details['class_number'] not in CLASSES:
            raise ValueError(f"Clase sin identificar: {video['id']}")
        video.update(details)
        grouped[details['class_number']].append(video)
    videos_by_id = {v['id']: v for v in index['videos']}
    inferred = {}
    for item in RECONSTRUCTIONS:
        absent = videos_by_id[item['missing_video_id']]
        assert not absent['captions'], 'Revisar reconstrucción: ya hay subtítulos reales.'
        assert (absent['class_number'], absent['part']) == (item['class_number'], item['part'])
        for ref in item['evidence']:
            video = videos_by_id[ref['video_id']]
            assert video['captions'], ref
            end = max(download.seconds(c['end']) for c in video['captions'])
            assert 0 <= download.seconds(ref['start']) < download.seconds(ref['end']) <= end + 1, ref
        item['file'] = f"reconstrucciones/clase-{item['class_number']}-parte-{item['part']}.txt"
        (ROOT/item['file']).write_text(render(item), encoding='utf-8')
        inferred[item['missing_video_id']] = item
    edits, omissions, chunks, sources, summaries = [], [], [], [], []
    totals = Counter()
    for number, edition in CLASSES.items():
        videos = sorted(grouped[number], key=lambda v: v['part'] or v['position'])
        expected = {v['parts_total'] for v in videos}
        assert len(expected) == 1
        assert [v['part'] for v in videos] == list(range(1, next(iter(expected))+1))
        missing = [v for v in videos if not v['captions']]
        coverage = f"{len(videos)-len(missing)}/{len(videos)} partes con subtítulos"
        transcript = [f'CLASE {number}: {edition["title"]}', '', 'TRANSCRIPCIÓN CON LIMPIEZA CONSERVADORA',
                      coverage, 'Texto completo disponible, con marcas por bloques y exclusiones administrativas registradas.',
                      'El reconocimiento automático puede conservar errores y fórmulas orales ambiguas.',
                      'Para la base de conocimiento corregida, consultar ../clases/clase-%s.txt.' % number,
                      'Los tiempos son relativos a cada video; no representan una línea temporal continua de toda la clase.', '']
        class_sources = []
        for video in videos:
            source = {'class_number': number, 'part': video['part'], 'parts_total': video['parts_total'],
                      'video_id': video['id'], 'title': video['title'], 'url': video['url'],
                      'playlist_position': video['position'], 'duration_seconds': video.get('duration_seconds')}
            transcript += ['='*70, f"PARTE {video['part']}/{video['parts_total']} — {video['title']}", video['url'], '']
            if not video['captions']:
                transcript += ['[PENDIENTE: NO SE RECUPERARON SUBTÍTULOS DE ESTA PARTE.]',
                               'La transcripción conserva este hueco. Existe un puente didáctico separado, no una transcripción:',
                               '../' + inferred[video['id']]['file'] if video['id'] in inferred else 'Sin reconstrucción editorial.', '']
                source['status'] = 'sin_subtitulos_recuperados'
                class_sources.append(source)
                continue
            caption = next((c for c in video['captions'] if c['vtt'].endswith('.es-orig.vtt')), video['captions'][0])
            path = SUBS / caption['vtt']
            stats, lines = download.read_vtt(path)
            source.update(status='disponible', selected_vtt=str(path.relative_to(PROJECT)),
                          sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                          language='es', automatic=True if path.name.endswith(('.es-orig.vtt','.es-local.vtt')) else None,
                          source_type='local_audio_transcription' if path.name.endswith('.es-local.vtt') else 'youtube_captions', **stats)
            if path.name.endswith('.es-local.vtt'):
                provenance=path.with_suffix('.json')
                if not provenance.exists():
                    raise ValueError(f'Falta la procedencia del ASR local: {path}')
                source['provenance_file']=str(provenance.relative_to(PROJECT))
            class_sources.append(source)
            buckets = defaultdict(list)
            for line in lines:
                match = re.fullmatch(r'\[([^]]+)\] (.+)', line)
                if not match:
                    raise ValueError(f'Formato inesperado: {line}')
                time, original = match.groups()
                sec = download.seconds(time)
                omitted = next((reason for a,b,reason in OMIT.get(video['id'], []) if a <= sec < b), None)
                if omitted:
                    omissions.append({'video_id': video['id'], 'time': time, 'text': original, 'reason': omitted})
                    continue
                text = original
                for label, pattern, replacement in RULES:
                    changed, count = re.subn(pattern, replacement, text, flags=re.I)
                    if count and changed != text:
                        totals[label] += count
                        edits.append({'video_id': video['id'], 'time': time, 'rule': label,
                                      'before': text, 'after': changed})
                    text = changed
                text = re.sub(r'\s+', ' ', text).strip(' ,;')
                if text:
                    buckets[int(sec)//60].append((sec, text))
            for minute, items in sorted(buckets.items()):
                start, end = items[0][0], items[-1][0]
                text = ' '.join(item[1] for item in items)
                # Un corte temporal puede caer a mitad de frase: no inventar
                # puntos ni mayúsculas para aparentar una edición gramatical.
                chunk = {'id': f'C{number}-P{video["part"]:02d}-M{minute:03d}',
                         'class_number': number, 'part': video['part'], 'video_id': video['id'],
                         'start_seconds': start, 'last_segment_start_seconds': end,
                         'url': video['url'] + f'&t={int(start)}s', 'text': text,
                         'status': 'transcripcion_normalizada_no_validada_como_formula'}
                chunks.append(chunk)
                transcript += [f'[{stamp(start)}–{stamp(end)}] {text}', '']
        sources.extend(class_sources)
        (ROOT/'transcripciones'/f'clase-{number}.txt').write_text('\n'.join(transcript), encoding='utf-8')
        clean = [f'CLASE {number}: {edition["title"]}', '', 'BASE DE CONOCIMIENTO DEPURADA',
                 'Edición conceptual de los subtítulos: no es una cita literal ni una transcripción palabra por palabra.',
                 coverage + '. Se conservan el enfoque, las demostraciones y los ejemplos identificados.',
                 'La notación se normaliza y las correcciones se distinguen del dictado original.', '']
        if missing:
            clean += ['COBERTURA INCOMPLETA:'] + [f"- Parte {v['part']}: {v['url']}" for v in missing] + ['']
            clean += ['Los apéndices rotulados como reconstrucción aportan continuidad didáctica; no recuperan los subtítulos ausentes.', '']
        for i, item in enumerate(edition['sections'], 1):
            clean += [f'{i}. {item["title"].upper()}', '', item['text'], '', 'Referencias de la clase:']
            for ref in item['references']:
                source = next(s for s in class_sources if s['video_id'] == ref['video_id'])
                assert source['status'] == 'disponible', ref
                assert 0 <= download.seconds(ref['start']) < download.seconds(ref['end']) <= download.seconds(source['end']) + 1
                clean += [f"- Parte {source['part']}, {ref['start']}–{ref['end']}: {source['url']}&t={int(download.seconds(ref['start']))}s"]
            if item['review']:
                clean += ['REVISIÓN PENDIENTE: ' + item['review']]
            clean.append('')
        class_reconstructions = [item for item in RECONSTRUCTIONS if item['class_number'] == number]
        for item in class_reconstructions:
            clean += ['='*70, 'APÉNDICE: ' + LABEL, '', render(item)]
        clean += ['CRITERIO DE USO', '',
                  'Usar esta edición como fuente pedagógica principal del curso. Los libros apoyan la comprobación física.',
                  'Las notas personales del usuario aún no se han incorporado. Los huecos no equivalen a temas que el profesor haya omitido.',
                  'Consultar el registro de correcciones y cobertura antes de convertir un fragmento en una explicación o un ejercicio web.', '']
        (ROOT/'clases'/f'clase-{number}.txt').write_text('\n'.join(clean), encoding='utf-8')
        summaries.append({'class_number': number, 'title': edition['title'],
                          'parts_expected': len(videos), 'parts_available': len(videos)-len(missing),
                          'missing_video_ids': [v['id'] for v in missing],
                          'parts_with_inferred_bridge': len(class_reconstructions),
                          'reconstruction_files': [item['file'] for item in class_reconstructions],
                          'knowledge_file': f'clases/clase-{number}.txt',
                          'transcript_file': f'transcripciones/clase-{number}.txt',
                          'editorial_sections': len(edition['sections']),
                          'platform_targets': PAGE_MAP[number]})
    write_json(ROOT/'auditoria/fuentes.json', sources)
    write_json(ROOT/'auditoria/limpieza.json', {'counts': dict(totals), 'edits': edits, 'omissions': omissions})
    write_json(ROOT/'base-conocimiento.json', {
        'schema_version': 1, 'generated_at': datetime.now(timezone.utc).isoformat(),
        'primary_source': 'Clases 18 a 25 de Canal USB; edición conceptual de subtítulos aportados por el usuario',
        'user_notes_status': 'pendientes_de_aportar', 'audio_and_board_verified': False,
        'classes': summaries, 'knowledge': CLASSES, 'reconstructions': RECONSTRUCTIONS,
        'complementary_references': EXTERNAL_REFERENCES})
    with (ROOT/'segmentos.jsonl').open('w', encoding='utf-8') as output:
        for chunk in chunks:
            output.write(json.dumps(chunk, ensure_ascii=False) + '\n')
    report = ['# Cobertura y preparación para la plataforma', '',
              f"{sum(s['status']=='disponible' for s in sources)}/{len(sources)} videos con subtítulos. Ocho clases reunidas.", '',
              '| Clase | Partes disponibles | Apartados depurados |', '|---|---:|---:|']
    for summary in summaries:
        report.append(f"| {summary['class_number']} | {summary['parts_available']}/{summary['parts_expected']} | {summary['editorial_sections']} |")
    report += ['', '## Huecos', '']
    for source in sources:
        if source['status'] != 'disponible':
            report.append(f"- Clase {source['class_number']}, parte {source['part']}: [{source['video_id']}]({source['url']}). Los metadatos recuperados no anuncian pistas manuales ni automáticas.")
    report += ['', '## Reconstrucciones didácticas', '',
               'Por indicación del usuario, los tres huecos tienen un puente editorial basado en los fragmentos vecinos. No son subtítulos recuperados ni garantizan cubrir todo lo dicho en esos videos. Se incluyen como apéndices en las ediciones depuradas; la transcripción y los segmentos conservan únicamente texto de subtítulos.', '']
    for item in RECONSTRUCTIONS:
        report.append(f"- [Clase {item['class_number']}, parte {item['part']}]({item['file']}): {item['confidence']}")
    report += ['', '## Mapa a las lecciones existentes', '']
    for summary in summaries:
        report.append(f"- Clase {summary['class_number']}: " + '; '.join(f"{module}: {', '.join(pages)}" for module,pages in summary['platform_targets'].items()) + '.')
    report += ['', '## Alcance de la revisión', '',
               'Los TXT de clases son una edición conceptual, más breve que el discurso completo. Los TXT de transcripciones conservan todo el texto disponible salvo los recortes registrados. La limpieza automática conserva fórmulas ambiguas; no las convierte en resultados validados.', '',
               'Se revisaron los ejes temáticos y los pasajes de las demostraciones y ejemplos incorporados. No se ha cotejado palabra por palabra con el audio ni se ha visto la pizarra. Los comentarios administrativos aún presentes fuera de los recortes identificados no pasan a los textos conceptuales.', '',
               'La integración de la plataforma se documenta en ../plataforma/content/comparacion-clases.md. Sus clases generadas utilizan esta edición conceptual; la transcripción bruta no sustituye las explicaciones revisadas. La construcción local y la publicación remota son estados distintos.', '',
               f'Bloques de transcripción: {len(chunks)}. Cambios automáticos registrados: {len(edits)}. Líneas administrativas excluidas: {len(omissions)}.', '']
    (ROOT/'COBERTURA.md').write_text('\n'.join(report), encoding='utf-8')
    links = ['# Textos por clase', '',
             'La edición depurada es la base conceptual para la web. La transcripción extensa permite volver al contexto hablado.', '',
             '| Clase | Tema | Edición depurada | Transcripción extensa | Partes |',
             '|---|---|---|---|---:|']
    for item in summaries:
        links.append(f"| {item['class_number']} | {item['title']} | [TXT]({item['knowledge_file']}) | [TXT]({item['transcript_file']}) | {item['parts_available']}/{item['parts_expected']} |")
    links += ['', '## Puentes para las partes sin subtítulos', '',
              'También están incluidos como apéndices en la edición depurada correspondiente. Son reconstrucciones inferidas, no transcripciones.', '']
    for item in RECONSTRUCTIONS:
        links.append(f"- [Clase {item['class_number']}, parte {item['part']}: {item['title']}]({item['file']})")
    links += ['', '[Descargar todos los textos](clases-fisica-textos.zip) · [Cobertura](COBERTURA.md) · [Correcciones](CORRECCIONES.md)', '']
    (ROOT/'INDICE.md').write_text('\n'.join(links), encoding='utf-8')
    with zipfile.ZipFile(ROOT/'clases-fisica-textos.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for directory in ['clases','transcripciones','reconstrucciones']:
            for path in sorted((ROOT/directory).glob('*.txt')):
                archive.write(path, path.relative_to(ROOT))
        for name in ['README.md','INDICE.md','COBERTURA.md','CORRECCIONES.md']:
            if (ROOT/name).exists(): archive.write(ROOT/name, name)
    print(f'Generadas {len(summaries)} clases, {len(chunks)} bloques y {len(edits)} registros de limpieza.')


if __name__ == '__main__':
    main()
