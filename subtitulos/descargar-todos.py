#!/usr/bin/env python3
"""Descarga reanudable de subtítulos españoles desde el video 53pcFWQnq5g.

Conserva VTT y metadatos, crea TXT sin las líneas solapadas de los subtítulos
automáticos y agrupa los títulos por clase/parte. Solo usa la biblioteca estándar.
"""
import argparse
from datetime import datetime, timezone
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
PLAYLIST = 'https://www.youtube.com/playlist?list=PLC11B12C9A476DA41'
FIRST_ID = '53pcFWQnq5g'
STAMP = r'(?:\d{2,}:)?\d{2}:\d{2}\.\d{3}'
CUE = re.compile(rf'^({STAMP}) --> ({STAMP})(?:[^\n]*)\n(.*?)(?=\n\s*\n|\Z)', re.M | re.S)


def save_json(path, value):
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    temporary.replace(path)


def seconds(stamp):
    result = 0.0
    for part in stamp.split(':'):
        result = result * 60 + float(part)
    return result


def read_vtt(path):
    source = path.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    if not source.startswith('WEBVTT'):
        raise ValueError('Falta la cabecera WEBVTT')
    cues = list(CUE.finditer(source))
    if not cues or len(cues) != source.count('-->'):
        raise ValueError('Marcas de tiempo ausentes o inválidas')
    lines, previous, previous_end = [], [], -1.0
    last_start = -1.0
    for cue in cues:
        start, end, body = cue.groups()
        if seconds(end) < seconds(start) or seconds(start) < last_start:
            raise ValueError('Marcas de tiempo fuera de orden')
        last_start = seconds(start)
        cleaned = html.unescape(re.sub(r'<[^>]*>', '', body))
        current = [' '.join(line.split()) for line in cleaned.splitlines() if line.strip()]
        # Quitar solo el solapamiento entre bloques contiguos, conservando
        # repeticiones separadas y sin corregir el contenido hablado.
        overlap = 0
        if seconds(start) <= previous_end + 0.1:
            for size in range(1, min(len(previous), len(current)) + 1):
                if previous[-size:] == current[:size]:
                    overlap = size
        lines.extend(f'[{start}] {line}' for line in current[overlap:])
        if current:
            previous = current
            previous_end = seconds(end)
    if not lines:
        raise ValueError('Subtítulos sin texto')
    return {'segments': len(cues), 'start': cues[0][1], 'end': cues[-1][2]}, lines


def classify(title):
    lesson = re.search(r'\b(?:clase|class|lesson)\s*[#Nnº°.:\s-]*?(\d+)\b', title, re.I)
    part = re.search(r'(?<!\d)(\d+)\s*/\s*(\d+)(?!\d)', title)
    result = {
        'class_number': int(lesson[1]) if lesson else None,
        'part': int(part[1]) if part else None,
        'parts_total': int(part[2]) if part else None,
    }
    if part and not 1 <= int(part[1]) <= int(part[2]):
        result['part_warning'] = f'Numeración ambigua en el título: {part[0]}; revisar sin asumir una corrección.'
    return result


def validate_inventory(data):
    entries = data.get('entries') or []
    if not entries or any(not isinstance(e, dict) for e in entries):
        raise ValueError('La lista está vacía o contiene entradas sin identificar')
    # --flat-playlist conserva las posiciones en requested_entries. No siempre
    # inyecta playlist_index en cada entrada URL (comprobado con yt-dlp real).
    requested = data.get('requested_entries')
    # Para la lista completa yt-dlp omite requested_entries. Solo usar el orden
    # si la cantidad coincide con playlist_count y no hay posiciones explícitas.
    if requested is None and all(e.get('playlist_index') is None for e in entries):
        if data.get('playlist_count') == len(entries):
            requested = list(range(1, len(entries) + 1))
    if requested is not None:
        if not isinstance(requested, (list, tuple)) or len(requested) != len(entries):
            raise ValueError('Las posiciones y las entradas tienen longitudes distintas')
        normalized = []
        for entry, position in zip(entries, requested):
            if type(position) is not int or position < 1:
                raise ValueError('La lista devuelve una posición inválida')
            if entry.get('playlist_index') not in (None, position):
                raise ValueError('Las dos fuentes de posición de la lista no coinciden')
            normalized.append({**entry, 'playlist_index': position})
        entries = normalized
    positions = [e.get('playlist_index') for e in entries]
    if any(type(p) is not int or p < 1 for p in positions):
        raise ValueError('YouTube no devolvió posiciones de lista verificables')
    if len(set(positions)) != len(positions):
        raise ValueError('La lista contiene posiciones duplicadas')
    entries = sorted(entries, key=lambda e: e['playlist_index'])
    starts = [i for i, entry in enumerate(entries) if entry.get('id') == FIRST_ID]
    if len(starts) != 1:
        raise ValueError('El inventario debe contener una única entrada del video inicial 53pcFWQnq5g')
    return entries[starts[0]:]


def inspect_folder(folder):
    captions = []
    for path in sorted(folder.glob('*.vtt')):
        try:
            stats, lines = read_vtt(path)
        except (ValueError, UnicodeError):
            continue
        text_path = path.with_suffix('.txt')
        origin = 'Transcripción automática LOCAL del audio (faster-whisper).' if path.name.endswith('.es-local.vtt') else 'Transcripción automática o manual de YouTube.'
        text_path.write_text(origin + ' Sin revisión editorial.\n'
                             'Tiempos relativos al video; VTT original conservado.\n\n'
                             + '\n'.join(lines) + '\n', encoding='utf-8')
        captions.append({'vtt': str(path.relative_to(ROOT)),
                         'text': str(text_path.relative_to(ROOT)),
                         'source_type': 'local_audio_transcription' if path.name.endswith('.es-local.vtt') else 'youtube_captions', **stats})
    return captions


def write_report(rows):
    groups = {}
    for row in rows:
        key = f"Clase {row['class_number']}" if row['class_number'] else 'Sin clase identificada'
        groups.setdefault(key, []).append(row)
    ready = sum(bool(row.get('captions')) for row in rows)
    report = ['# Subtítulos de Física II', '', f'Lista: {PLAYLIST}', '',
              f"Desde {FIRST_ID} (posición {rows[0]['position']}) hasta el final. Con subtítulos verificados: {ready}/{len(rows)}.", '',
              'Los TXT conservan tiempos de cada video. Las fórmulas y unidades requieren revisión.', '']
    summaries = []
    for name, videos in groups.items():
        videos.sort(key=lambda v: v['position'])
        totals = sorted({v['parts_total'] for v in videos if v['parts_total'] and not v.get('part_warning')})
        present = {v['part'] for v in videos if v['part'] and not v.get('part_warning')}
        missing = sorted(set(range(1, totals[0] + 1)) - present) if len(totals) == 1 else []
        report += [f'## {name}', '']
        if missing:
            report += [f'Partes no identificadas inequívocamente en los títulos: {missing}.', '']
        if len(totals) > 1:
            report += ['Los títulos discrepan sobre el total de partes; revisar agrupación.', '']
        parts = [v['part'] for v in videos if v['part'] and not v.get('part_warning')]
        if len(parts) != len(set(parts)):
            report += ['Hay números de parte repetidos; revisar títulos.', '']
        for video in videos:
            title = video['title'].replace('[', '\\[').replace(']', '\\]').replace('\n', ' ')
            report += [f"- **{video['position']:03d}** [{title}]({video['url']}) — {video['status']}"]
            if video.get('part_warning'):
                report += [f"  - {video['part_warning']}"]
            for caption in video.get('captions', []):
                report += [f"  - [TXT]({quote(caption['text'])}) · [VTT]({quote(caption['vtt'])}) · hasta {caption['end']}"]
        report.append('')
        summaries.append({'class': name, 'declared_totals': totals, 'missing_parts': missing,
                          'positions': [v['position'] for v in videos]})
    save_json(ROOT / 'indice.json', {'updated_at': datetime.now(timezone.utc).isoformat(),
                                    'playlist': PLAYLIST, 'start_index': rows[0]['position'], 'start_video_id': FIRST_ID,
                                    'with_captions': ready, 'total': len(rows),
                                    'classes': summaries, 'videos': rows})
    (ROOT / 'INDICE.md').write_text('\n'.join(report), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reintentar', action='store_true', help='Usar el inventario guardado y reintentar pendientes')
    parser.add_argument('--actualizar-lista', action='store_true', help='Volver a consultar la lista completa')
    parser.add_argument('--solo-indice', action='store_true', help='Revisar archivos e inventario locales sin conectarse a YouTube')
    args = parser.parse_args()
    command = [sys.executable, str(ROOT / 'herramientas/yt-dlp'), '--ignore-config',
               '--socket-timeout', '15', '--retries', '1', '--extractor-retries', '1']
    inventory = ROOT / 'playlist-desde-53pcFWQnq5g.json'
    if args.solo_indice and not inventory.exists():
        print('Falta el inventario local.', file=sys.stderr)
        return 1
    if inventory.exists() and (not args.actualizar_lista or args.solo_indice):
        data = json.loads(inventory.read_text())
        entries = validate_inventory(data)
    else:
        print('Obteniendo posiciones y títulos de la lista (máximo 90 segundos)...', flush=True)
        try:
            result = subprocess.run(command + ['--flat-playlist', '--dump-single-json', PLAYLIST],
                                    capture_output=True, text=True, timeout=90)
            (ROOT / 'inventario.log').write_text(result.stderr)
            # Conservar la respuesta incluso si la validación posterior falla.
            (ROOT / 'inventario-respuesta.json').write_text(result.stdout)
            if result.returncode:
                print(result.stderr, file=sys.stderr)
                return 1
            data = json.loads(result.stdout)
            entries = validate_inventory(data)
            save_json(inventory, data)
        except (subprocess.TimeoutExpired, ValueError) as error:
            print(f'No se pudo verificar el inventario: {error}', file=sys.stderr)
            return 1
    rows = []
    for entry in entries:
        video_id = entry.get('id', '')
        if not re.fullmatch(r'[A-Za-z0-9_-]{11}', video_id):
            print(f'Identificador de video inesperado: {video_id!r}', file=sys.stderr)
            return 1
        title = entry.get('title') or f'Video {video_id} (título no disponible)'
        rows.append({'position': entry['playlist_index'], 'id': video_id, 'title': title,
                     'url': f'https://www.youtube.com/watch?v={video_id}',
                     **classify(title), 'status': 'pendiente', 'captions': []})
    write_report(rows)
    for number, row in enumerate(rows, 1):
        folder = ROOT / 'videos' / row['id']
        folder.mkdir(parents=True, exist_ok=True)
        # Reutilizar el subtítulo que ya se verificó durante la prueba inicial.
        original = next(ROOT.glob(f"* - {row['id']}.es-orig.vtt"), None)
        if original and not list(folder.glob('*.vtt')):
            try:
                read_vtt(original)
                shutil.copy2(original, folder / f"{row['id']}.es-orig.vtt")
            except (ValueError, UnicodeError):
                pass
        row['captions'] = inspect_folder(folder)
        info_paths = list(folder.glob('*.info.json'))
        print(f"[{number}/{len(rows)}] {row['position']:03d} — {row['title']}", flush=True)
        if not args.solo_indice and not (row['captions'] and info_paths):
            # Si ya tenemos el VTT, basta obtener metadatos/título completo.
            caption_args = [] if row['captions'] else ['--write-subs', '--write-auto-subs',
                '--sub-langs', 'es-orig,es,es-ES,es-419', '--sub-format', 'vtt', '--sleep-subtitles', '3']
            log = folder / 'descarga.log'
            try:
                with log.open('w') as output:
                    result = subprocess.run(command + ['--no-playlist', '--skip-download',
                        '--ignore-no-formats-error', '--write-info-json', '--windows-filenames',
                        '--newline', '-P', str(folder), '-o', '%(title).150B [%(id)s].%(ext)s',
                        *caption_args, row['url']], stdout=output, stderr=subprocess.STDOUT, timeout=120)
                row['exit_code'] = result.returncode
            except subprocess.TimeoutExpired:
                row['exit_code'] = 124
                with log.open('a') as output:
                    output.write('\nSe alcanzó el límite de 120 segundos por video.\n')
            row['captions'] = inspect_folder(folder)
        info_paths = sorted(folder.glob('*.info.json'))
        if info_paths:
            try:
                info = json.loads(info_paths[0].read_text())
                row['title'] = info.get('title') or row['title']
                row.pop('part_warning', None)
                row.update(classify(row['title']))
                row['metadata'] = str(info_paths[0].relative_to(ROOT))
                row['duration_seconds'] = info.get('duration')
                row['channel'] = info.get('channel')
            except (ValueError, OSError):
                row['metadata_error'] = True
        row['status'] = 'subtítulos verificados' if row['captions'] else ('pendiente de descarga' if args.solo_indice else 'pendiente: revisar descarga.log')
        if row['captions'] and all(c.get('source_type') == 'local_audio_transcription' for c in row['captions']):
            row['status'] = 'transcripción local generada; pendiente de revisión editorial'
        print(f"    {row['status']}", flush=True)
        write_report(rows)
    ready = sum(bool(row['captions']) for row in rows)
    label = 'Revisión local' if args.solo_indice else 'Terminado'
    print(f'\n{label}: {ready}/{len(rows)} videos con subtítulos. Índice: {ROOT / "INDICE.md"}')
    return 0 if args.solo_indice or ready == len(rows) else 2


if __name__ == '__main__':
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print('\nInterrumpido. Puedes repetir el comando para continuar con los pendientes.', file=sys.stderr)
        sys.exit(130)
