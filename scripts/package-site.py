"""Prepara únicamente los archivos públicos; no publica fuentes ni informes."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'plataforma' / 'dist'
TARGET = ROOT / '_site'
if TARGET.exists():
    shutil.rmtree(TARGET)
shutil.copytree(SOURCE, TARGET, ignore=shutil.ignore_patterns('lab', 'modulos', '__pycache__'))
(TARGET / '.nojekyll').touch()
assert (TARGET / 'index.html').is_file()
print(f'Sitio preparado: {sum(p.is_file() for p in TARGET.rglob("*"))} archivos')

