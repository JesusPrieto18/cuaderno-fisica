#!/usr/bin/env python3
"""Verificación de trazabilidad, cobertura y cuentas independientes de ejemplos."""
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-10, abs_tol=1e-9), (a,b)


def main():
    data = json.loads((ROOT/'base-conocimiento.json').read_text())
    sources = json.loads((ROOT/'auditoria/fuentes.json').read_text())
    ids = {s['video_id'] for s in sources}
    assert len(ids) == len(sources) == 38
    assert [c['class_number'] for c in data['classes']] == list(range(18,26))
    for source in sources:
        if source['status'] == 'disponible':
            raw = (ROOT.parent/source['selected_vtt']).read_bytes()
            assert hashlib.sha256(raw).hexdigest() == source['sha256']
    for summary in data['classes']:
        for field in ['knowledge_file','transcript_file']:
            text = (ROOT/summary[field]).read_text()
            assert f"CLASE {summary['class_number']}" in text
            assert '\ufffd' not in text
        transcript = (ROOT/summary['transcript_file']).read_text()
        assert transcript.count('[PENDIENTE:') == len(summary['missing_video_ids'])
        for video in summary['missing_video_ids']:
            assert video in (ROOT/summary['knowledge_file']).read_text()
    chunks = [json.loads(line) for line in (ROOT/'segmentos.jsonl').read_text().splitlines()]
    assert len({c['id'] for c in chunks}) == len(chunks)
    assert all(c['video_id'] in ids and c['text'] for c in chunks)
    assert {c['video_id'] for c in chunks} == {s['video_id'] for s in sources if s['status']=='disponible'}
    reconstructions = data['reconstructions']
    assert len(reconstructions) == 3
    assert {r['missing_video_id'] for r in reconstructions} == {s['video_id'] for s in sources if s['status']!='disponible'}
    for item in reconstructions:
        assert item['status'] == 'reconstruccion_inferida_no_transcripcion'
        text = (ROOT/item['file']).read_text()
        assert 'NO TRANSCRIPCIÓN' in text and item['missing_video_id'] in text
        assert text in (ROOT/f"clases/clase-{item['class_number']}.txt").read_text()
        assert not any(c['video_id'] == item['missing_video_id'] for c in chunks)
        assert all(ref['video_id'] != item['missing_video_id'] for ref in item['evidence'])
    with ZipFile(ROOT/'clases-fisica-textos.zip') as archive:
        assert archive.testzip() is None
        assert len([n for n in archive.namelist() if n.startswith('clases/')]) == 8
        assert len([n for n in archive.namelist() if n.startswith('transcripciones/')]) == 8
        assert len([n for n in archive.namelist() if n.startswith('reconstrucciones/')]) == 3
    # Datos y conservación en los ejemplos recuperados.
    assert .892 < .92/1.03 < .894
    close((2/3)/.9, 20/27)
    close(79.6*4.184, 333.0464)
    delta_u = 50-20
    close(36-delta_u, 6)
    close(-delta_u-13, -43)
    close((22-10)+6, 18)
    # Dos caminos entre (p0,V0) y (2p0,2V0): balances de energía y entropía.
    n,R,T0=1,8.314,300
    cv,cp=1.5*R,2.5*R
    wa=n*R*T0*math.log(2)
    wb=n*R*T0*(3-math.log(2))
    qa=wa+3*n*cv*T0
    qb=-n*R*T0*math.log(2)+3*n*cp*T0
    close(qa-wa,qb-wb)
    close(n*R*math.log(2)+n*cv*math.log(4),-n*R*math.log(2)+n*cp*math.log(4))
    # Ejemplo inferido: verificar balances y estados sin validar su atribución.
    for gamma in [1.4, 5/3]:
        cv = R/(gamma-1)
        for r in [2, 3, 10]:
            ta, va = 300, .04
            pa = n*R*ta/va
            vb, vc = va/r, va
            tb = tc = ta*r**(gamma-1)
            pb, pc = pa*r**gamma, pa*tb/ta
            close(pb*vb, n*R*tb)
            close(pc*vc, n*R*tc)
            close(ta*va**(gamma-1), tb*vb**(gamma-1))
            qab, qbc, qca = 0, n*R*tb*math.log(r), n*cv*(ta-tc)
            wab, wbc, wca = n*cv*(ta-tb), qbc, 0
            close(qab-wab, n*cv*(tb-ta))
            close(qbc-wbc, 0)
            close(qca-wca, n*cv*(ta-tc))
            work = wab+wbc+wca
            close(work, qab+qbc+qca)
            eta = work/qbc
            close(eta, 1-(1-ta/tb)/((gamma-1)*math.log(r)))
            assert 0 < eta < 1-ta/tb
            close(n*R*math.log(r)+n*cv*math.log(ta/tc), 0)
    # Cámaras: B isentrópica; no se omiten los términos de volumen en A.
    for gamma in [1.4,5/3]:
        cv=R/(gamma-1)
        r=27/8
        vb=r**(-1/gamma)
        va=2-vb
        tb=T0*r**((gamma-1)/gamma)
        ta=T0*r*va
        dsb=n*cv*math.log(tb/T0)+n*R*math.log(vb)
        dsa=n*cv*math.log(ta/T0)+n*R*math.log(va)
        close(dsb,0)
        assert dsa > 0
        incorrect=n*cv*(math.log(ta/T0)+math.log(tb/T0))
        assert not math.isclose(dsa,incorrect,rel_tol=1e-4)
    # Las lecciones propuestas realmente existen.
    for summary in data['classes']:
        for module, pages in summary['platform_targets'].items():
            source=json.loads((ROOT.parent/f'plataforma/dist/modulos/{module}.json').read_text())
            available={p['id'] for p in source['pages']}
            assert set(pages) <= available
    report={'classes':len(data['classes']),'videos':len(sources),
            'videos_with_captions':sum(s['status']=='disponible' for s in sources),
            'missing':[s['video_id'] for s in sources if s['status']!='disponible'],
            'inferred_bridges':len(reconstructions),
            'transcript_blocks':len(chunks),'checks':'passed',
            'limits':'No verifica fidelidad al audio, pizarra ni que las reconstrucciones coincidan con los videos ausentes. Comprueba la coherencia física del ciclo bajo sus hipótesis.'}
    (ROOT/'auditoria/verificacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False))


if __name__ == '__main__':
    main()
