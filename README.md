# Cuaderno de Física · FS-1112

Plataforma estática de estudio de hidrostática y termodinámica, organizada por las clases 18–25. Incluye explicaciones universitarias, fórmulas KaTeX, ejercicios y laboratorios interactivos. No requiere base de datos ni cuenta para estudiar. El progreso se guarda en cada navegador, sin sincronización entre dispositivos.

Este repositorio es la copia de trabajo para GitHub Pages. Reúne la plataforma y las fuentes de las clases que antes estaban fuera del repositorio de Sites. El recorrido unifica clases, aclaraciones, símbolos y práctica en ocho páginas. Las antiguas páginas de temas redirigen al apartado correspondiente. El formulario comparte una selección editorial con las clases; las ampliaciones se consultan por separado, sin afirmar que estén excluidas del examen.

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
- `plataforma/content/`: integración, deducciones y diagramas de las clases. Los archivos `unified-*.json` seleccionan las fórmulas del formulario; `formula-lessons-*.json` desarrolla los apartados y las reconstrucciones con concepto, origen, deducción y resultado. `pedagogy.py` los integra.
- `conocimiento/`: fuentes editoriales, textos depurados, trazabilidad y reconstrucciones identificadas.
- `subtitulos/`: índice y subtítulos necesarios para regenerar las fuentes, sin herramientas descargadas ni metadatos de acceso temporal.
- `scripts/`: construcción, comprobación y empaquetado.
- `.github/workflows/pages.yml`: validación y publicación automática desde `main`.

Para modificar los textos fuente de las clases, editar `conocimiento/editorial.py` o `conocimiento/reconstrucciones.py`, ejecutar `python conocimiento/generar.py` y actualizar sus desarrollos correspondientes en `plataforma/content/formula-lessons-*.json` antes de construir. La web distingue el desarrollo editorial de los TXT archivados. Hay 35 de 38 partes con subtítulos; las otras tres son reconstrucciones didácticas identificadas, no transcripciones del profesor.

El laboratorio hidrostático ya está generado y funciona sin instalar Anatomy. Su generador opcional en `plataforma/dist/lab/build.mjs` depende de esa herramienta; no forma parte de la construcción normal.

## GitHub Pages

Crear un repositorio público y, en **Settings → Pages → Build and deployment**, seleccionar **GitHub Actions**. Cada actualización de `main` construye, valida y publica `_site/`. Las solicitudes de cambio ejecutan las comprobaciones sin publicar.

El sitio usa enlaces relativos para funcionar también bajo la ruta de un repositorio, por ejemplo `/cuaderno-fisica/`. Solo `_site/` se publica como web; el repositorio público contiene además las fuentes. Los PDF originales, credenciales, dependencias instaladas y configuración de Sites no se incluyen.

La documentación dentro de `plataforma/` y `conocimiento/` conserva notas históricas de revisiones anteriores. Este README describe el procedimiento de publicación actual.

## Fuentes y atribución

Guía independiente basada en las clases de Canal USB, el programa FS-1112 y referencias a Sears–Zemansky y Douglas Figueroa. Las figuras de terceros conservan su atribución; sus derechos y las licencias de las bibliotecas no se modifican por publicar este repositorio. Consultar la página de fuentes de la plataforma y los avisos incluidos en los recursos.

## Lectura y respaldo sin conexión

Las figuras estáticas están centradas, con ancho máximo de 520 px y enlaces para ampliarlas; el texto permanece en flujo normal. `npm run build` genera también `dist/cuaderno-fisica-sin-conexion.zip`, disponible desde la portada. El ZIP contiene el sitio completo y sus fuentes tipográficas locales; no incluye las fuentes de construcción. Descomprimir y abrir `index.html` permite estudiar sin conexión (los videos externos necesitan Internet).

La selección conserva los 42 apartados de clase y las tres reconstrucciones identificadas. La búsqueda consulta únicamente las ocho clases para evitar resultados duplicados. La práctica se agrupa por temas y después por problemas generales, sin repetir referencias de Sears entre clases. Cada grupo alcanza diez actividades mediante referencias verificadas y, cuando faltan, ejercicios propios identificados con solución. La exclusión de contenido de un examen concreto requiere el alcance indicado por el profesor.

## Móvil y tablet

Hasta 1100 px, el encabezado tiene un menú desplegable, la clase actual se centra en la barra horizontal y el índice de clase comienza plegado. En tablet, la lectura usa una columna amplia. Los controles tienen objetivos táctiles de al menos 44 px; las fórmulas largas y gráficas conservan desplazamiento local. `plataforma/dist/responsive.css` y `responsive.js` contienen esta adaptación. El menú y el índice siguen utilizables sin JavaScript.

La comprobación de interacción está en `plataforma/qa/responsive-browser.js` (servidor local en el puerto 8774). Se revisaron anchos de 320, 390, 768, 820, 1024 y 1280 px, navegación horizontal, teclado, enlaces a apartados y simuladores.

## Auditoría de práctica y lectura

`sears-inventory-*.json` registra categoría original, número, página impresa y página PDF. `sears-plan-*.json` asigna cada referencia una sola vez. `practice-own-*.json` completa los grupos: su título debe coincidir exactamente con el plan. La construcción rechaza duplicados, categorías incorrectas y grupos con menos de diez actividades. `dist/practice-audit.json` publica la asignación. Las preguntas P y los desafíos no sustituyen ejercicios por sección ni problemas generales.

`openstax-review.json` documenta las 27 secciones contrastadas, límites de la revisión y propuestas. `lecturas.html` explica los aportes incorporados y enlaza las lecturas por clase. Los diagramas nuevos y las preguntas de comprensión son originales; no se reproducen imágenes ni enunciados de OpenStax.

La revisión de diciembre de 2026 reúne 32 grupos de práctica: 303 referencias únicas de Sears y 75 ejercicios propios resueltos. Las clases tienen 42 apartados desarrollados y tres reconstrucciones identificadas. `qa/pedagogy-browser.js` comprueba las ocho clases a 320, 390, 768, 1024 y 1280 px; `qa/pedagogy-report.json` registra el último resultado.
