# Cuaderno de Física · FS-1112

Guía estática en español de hidrostática y termodinámica. El recorrido principal sigue las clases 18 a 25, con textos de `../conocimiento/`. Los módulos de consulta editables están en `dist/modulos/*.json` y el generador en `build.py`.

## Ejecutar

```sh
npm ci
npm run build
python3 -m http.server 8769 --bind 127.0.0.1 --directory dist
```

Abrir http://127.0.0.1:8769. Las lecciones HTML también funcionan sin JavaScript. La búsqueda, el progreso y los simuladores sí lo necesitan. El progreso se guarda solo en localStorage.

## Fuentes

El programa y los dos textos originales están en la carpeta superior. El OCR y las notas de lectura están en `../investigacion/`; no publicar los PDF ni las extracciones. Véase `dist/fuentes.html`.

## Diseño

Interpretación independiente de DESIGN-harvard-sites.md. KaTeX_Main para el texto y fuentes matemáticas KaTeX para las fórmulas, con tamaño base de 16 px. El navbar conserva Times New Roman y Arial. Contenedor de lectura sin ancho máximo, con separación lateral de 24 px (16 px en móvil). Diagramas deterministas SVG para conservar exactitud física.

## Fórmulas y recomendaciones

Las fórmulas se escriben en atributos `data-tex` del HTML de cada módulo; `formulas` contiene el catálogo del formulario, con significado y unidad de cada símbolo y condiciones de aplicación. `recommendations` documenta las referencias verificadas de Sears por lección. No editar las páginas de lección generadas: se reconstruyen desde `dist/modulos/*.json`.

KaTeX se ejecuta durante la construcción con validación estricta, salida HTML + MathML y recursos locales. Las ecuaciones siguen disponibles sin JavaScript. La búsqueda, el filtrado del formulario, los controles del laboratorio y el progreso sí requieren JavaScript.

```sh
node qa/validate-content.mjs
npm run build
npm run test:math
```

Node.js y Python 3 son necesarios para reconstruir el sitio. Las dependencias Node están fijadas por `package-lock.json`. La ilustración de hidrostática existente se puede reconstruir con `node dist/lab/build.mjs` cuando la skill Anatomy está instalada en su ruta documentada; después ejecutar `npm run build` para renderizar sus fórmulas.


## Revisión didáctica de diciembre de 2026

Las 24 lecciones incorporan una explicación breve y una figura junto a cada apartado conceptual. Se añadieron 89 pasos de deducción, además de la deducción de conversiones y diferencias de temperatura. Se distingue entre definiciones, principios experimentales y consecuencias matemáticas. El formulario enlaza a `#fundamento` en cada lección.

Las conversiones usan las lecturas `T_K`, `T_C` y `T_F`, con ejemplos de sustitución. Se retiró la notación de temperatura dividida por unidad en lecciones, referencia, formulario e índice de búsqueda. En las leyes termodinámicas, la temperatura absoluta conserva su unidad K.

Formulario, catálogo de laboratorios y experiencias térmicas usan CSS Grid. Las ecuaciones de bloque se centran; las que no caben conservan desplazamiento horizontal local. Las figuras también conservan un tamaño mínimo para que sus etiquetas se puedan leer en móvil.

Los 56 diagramas nuevos se generan con `python3 content/diagrams.py`. Hay tres recortes de Sears en `dist/assets/figuras-sears/`, con atribución y advertencias sobre redondeos en los pies de figura. `content/section-guides.json` y `content/derivations.py` conservan los textos añadidos; `python3 content/integrate.py` los vuelve a incorporar en los módulos editables y regenera diagramas. Los cambios manuales en esos bloques deben hacerse en esas fuentes para conservarlos al ejecutar la integración. El resto del contenido se edita directamente en los módulos. Después ejecutar `npm run build`.

Comprobaciones adicionales: `node qa/revision-v3.mjs`. Comprueban cobertura visual, existencia de archivos y fundamentos, ausencia de la notación retirada, IDs únicos y filtros del formulario usando DOM. El renderizado KaTeX y los enlaces se comprueban con los comandos anteriores y `node qa/check-links.mjs`.

Estado de entrega: cambios locales completos; publicación pendiente porque el host del repositorio no resuelve DNS en este entorno. La comprobación de layout en navegador quedó pendiente: Chrome no pudo iniciarse por restricciones de sockets. Los diagramas y los recortes se inspeccionaron como imágenes renderizadas.

## Base principal de las clases

Por indicación del usuario, la base pedagógica principal para la siguiente revisión
es `../conocimiento/clases/clase-18.txt` a `clase-25.txt`, generada desde los
subtítulos de las clases 18 a 25 de Canal USB. Hay 35 de 38 partes recuperadas:
faltan las partes 2 de las clases 20, 21 y 25. Las notas personales del usuario
todavía no se han incorporado. Los libros se mantienen como contraste físico.
Por indicación posterior del usuario, esas tres partes tienen puentes didácticos
inferidos en `../conocimiento/reconstrucciones/` y en los apéndices de sus TXT.
No modifican la cobertura de subtítulos. Al utilizarlos se deben conservar su
identificación editorial y sus hipótesis, especialmente en el ciclo de la clase 25.

`../conocimiento/base-conocimiento.json` contiene los apartados depurados y sus
referencias a videos y tiempos. `../conocimiento/COBERTURA.md` relaciona cada clase
con los módulos existentes, y `../conocimiento/CORRECCIONES.md` documenta las
correcciones conceptuales y las limitaciones. La versión extensa está en
`../conocimiento/transcripciones/`; no reutilizar sus fórmulas orales sin revisión.

La edición ya está integrada localmente en `dist/clase-18.html` a `clase-25.html`.
La portada sigue ese recorrido; `dist/temas.html` conserva la consulta de los
24 temas anteriores. Cada tema enlaza a los apartados de clase correspondientes.
El ciclo inferido de la clase 25 mantiene su identificación y sus hipótesis;
no se presenta como un enunciado recuperado.

## Integración del recorrido por clases

`content/course.py` toma los 42 apartados y los tres puentes de la base de
conocimiento y los incorpora completos. Añade ocho ejercicios existentes,
referencias a video y minuto, descargas y enlaces a las ampliaciones. La búsqueda
incluye las ocho clases y los 24 temas. El progreso de clases se contabiliza
separadamente del historial previo de los temas, que se conserva.

`content/course_math.py` traduce explícitamente los bloques matemáticos a TeX.
`content/course-math-sources.json` permite detectar cambios en el párrafo fuente
antes de reutilizar una traducción desactualizada. `content/course_diagrams.py`
genera diez figuras nuevas, además de las reutilizadas de la guía.
La comparación está documentada en `content/comparacion-clases.md`.

La construcción requiere también Beautiful Soup 4, especificado en
`requirements.txt` y ya disponible en el entorno de esta revisión. No se
descargaron nuevas dependencias. Desde la raíz del proyecto:

```sh
python3 conocimiento/generar.py
python3 conocimiento/verificar.py
npm --prefix plataforma run build
```

Desde `plataforma/`, comprobar con `node qa/course.mjs`,
`node qa/validate-content.mjs`, `node qa/check-links.mjs`,
`node qa/revision-v3.mjs` y `npm run test:math`.
El informe de cobertura es `qa/course-report.json`. Las figuras nuevas se
inspeccionaron renderizadas. Chrome sigue bloqueado por las restricciones de
sockets: no se declara una prueba visual final en navegador. Publicación remota
no realizada en esta revisión.
