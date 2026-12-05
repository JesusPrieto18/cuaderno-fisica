# Cuaderno de Física · FS-1112

Plataforma estática de estudio de hidrostática y termodinámica, organizada por las clases 18–25. Incluye explicaciones universitarias, fórmulas KaTeX, ejercicios y laboratorios interactivos. No requiere base de datos ni cuenta para estudiar. El progreso se guarda en cada navegador, sin sincronización entre dispositivos.

Este repositorio es la copia de trabajo para GitHub Pages. Reúne la plataforma y las fuentes de las clases que antes estaban fuera del repositorio de Sites. La migración conserva el contenido actual; su unificación pedagógica se realizará en una revisión posterior.

## Construcción local

Requisitos: Node.js 22, Python 3.12 y Git.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r plataforma/requirements.txt
npm ci --prefix plataforma
bash scripts/build-and-check.sh
python scripts/package-site.py
python -m http.server 8769 --directory _site
```

Abrir http://localhost:8769. Las fórmulas se generan antes de publicar y sus fuentes están incluidas localmente.

## Estructura y edición

- `plataforma/`: generadores, estilos, scripts y versión HTML.
- `plataforma/dist/modulos/`: contenido editable de los temas.
- `plataforma/content/`: integración, deducciones y diagramas de las clases.
- `conocimiento/`: fuentes editoriales, textos depurados, trazabilidad y reconstrucciones identificadas.
- `subtitulos/`: índice y subtítulos necesarios para regenerar las fuentes, sin herramientas descargadas ni metadatos de acceso temporal.
- `scripts/`: construcción, comprobación y empaquetado.
- `.github/workflows/pages.yml`: validación y publicación automática desde `main`.

Para modificar los textos de las clases, editar `conocimiento/editorial.py` o `conocimiento/reconstrucciones.py`, ejecutar `python conocimiento/generar.py` y después construir. Hay 35 de 38 partes con subtítulos; las otras tres son reconstrucciones didácticas identificadas, no transcripciones del profesor.

El laboratorio hidrostático ya está generado y funciona sin instalar Anatomy. Su generador opcional en `plataforma/dist/lab/build.mjs` depende de esa herramienta; no forma parte de la construcción normal.

## GitHub Pages

Crear un repositorio público y, en **Settings → Pages → Build and deployment**, seleccionar **GitHub Actions**. Cada actualización de `main` construye, valida y publica `_site/`. Las solicitudes de cambio ejecutan las comprobaciones sin publicar.

El sitio usa enlaces relativos para funcionar también bajo la ruta de un repositorio, por ejemplo `/cuaderno-fisica/`. Solo `_site/` se publica como web; el repositorio público contiene además las fuentes. Los PDF originales, credenciales, dependencias instaladas y configuración de Sites no se incluyen.

La documentación dentro de `plataforma/` y `conocimiento/` conserva notas históricas de revisiones anteriores. Este README describe el procedimiento de publicación actual.

## Fuentes y atribución

Guía independiente basada en las clases de Canal USB, el programa FS-1112 y referencias a Sears–Zemansky y Douglas Figueroa. Las figuras de terceros conservan su atribución; sus derechos y las licencias de las bibliotecas no se modifican por publicar este repositorio. Consultar la página de fuentes de la plataforma y los avisos incluidos en los recursos.
