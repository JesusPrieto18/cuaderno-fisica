"""Construye un respaldo autocontenido sin descargar recursos externos."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'plataforma' / 'dist'
TARGET = SOURCE / 'cuaderno-fisica-sin-conexion.zip'
with ZipFile(TARGET, 'w', compression=ZIP_DEFLATED) as archive:
    for path in sorted(SOURCE.rglob('*')):
        relative = path.relative_to(SOURCE)
        if not path.is_file() or path == TARGET or relative.parts[0] in ('lab','modulos'):
            continue
        info = ZipInfo(relative.as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        content = path.read_bytes()
        if relative.as_posix() == 'index.html':
            content = re.sub(r'<a[^>]+href="cuaderno-fisica-sin-conexion\.zip"[^>]*>.*?</a>', '<span>Estás usando la copia sin conexión.</span>', content.decode()).encode()
        archive.writestr(info, content)
    archive.writestr('LEEME.txt', 'CUADERNO DE FÍSICA — ESTUDIAR SIN CONEXIÓN\n\nDescomprime todo el ZIP y abre index.html en un navegador.\nIncluye fórmulas, figuras, búsqueda y laboratorios. Los videos externos requieren conexión.\nEl progreso depende del almacenamiento permitido por el navegador y no se sincroniza con la web.\nLos TXT son las fuentes editoriales; las páginas HTML contienen la guía unificada.\n')
print(f'Respaldo sin conexión: {TARGET.stat().st_size} bytes')
