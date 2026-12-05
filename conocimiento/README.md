# Base de conocimiento de las clases de Física II

La fuente pedagógica principal pasa a ser el contenido recuperado de las clases
18 a 25 de Canal USB. Los textos de referencia se usan para contrastar conceptos,
notación y condiciones; las notas personales del usuario se incorporarán cuando
estén disponibles. Esto no convierte los errores del reconocimiento de voz en
afirmaciones válidas de física.

## Archivos que se deben usar

- **`clases/clase-18.txt` a `clases/clase-25.txt`**: ocho archivos depurados,
  uno por clase. Reúnen explicaciones, deducciones y ejemplos de todas las partes
  disponibles. Son una edición conceptual más breve que el discurso, con
  referencias a video y minuto y correcciones explícitas.
- **`transcripciones/clase-18.txt` a `transcripciones/clase-25.txt`**: versión
  extensa de cada clase. Agrupa las partes en orden, elige una sola pista
  española por video, elimina duplicaciones de los subtítulos progresivos,
  normaliza términos reconocibles y quita los avisos administrativos identificados.
  Conserva el resto del texto, incluidas expresiones orales que aún puedan ser
  ambiguas. No se deben copiar fórmulas de esta capa sin revisarlas.
- `reconstrucciones/`: tres puentes didácticos inferidos para las partes sin
  subtítulos. También aparecen como apéndices en las clases 20, 21 y 25, con
  evidencia, hipótesis y límites explícitos. No son palabras recuperadas del profesor.
- `clases-fisica-textos.zip`: ambos juegos de TXT, los tres puentes y su documentación.
- `base-conocimiento.json`: apartados conceptuales con referencias, límites de
  revisión, cobertura y mapa a las páginas existentes. El campo `reconstructions`
  contiene los puentes por separado, con estado `reconstruccion_inferida_no_transcripcion`.
- `segmentos.jsonl`: bloques de transcripción con identificador, video y tiempo
  para búsqueda y recuperación de contexto. No es una colección de afirmaciones
  físicas individualmente validadas.
- `auditoria/fuentes.json`: inventario de partes y huellas SHA-256 de los VTT.
- `auditoria/limpieza.json`: cambios automáticos antes/después y exclusiones.
- `CORRECCIONES.md`: decisiones conceptuales que requieren algo más que cambiar
  ortografía. `COBERTURA.md`: partes ausentes y relación con la plataforma.

## Cobertura y límites

Se recuperaron 35 de 38 videos. Las partes 2 de las clases 20, 21 y 25 no tienen
subtítulos recuperados; sus metadatos no anuncian pistas manuales ni automáticas.
Cada TXT señala el hueco. Las clases 18, 19, 22, 23 y 24 tienen todas sus partes;
las clases 20, 21 y 25 tienen cobertura parcial. “Todas las partes” se refiere a
archivos disponibles, no a fidelidad absoluta de la transcripción.

Por indicación posterior del usuario, se añadieron reconstrucciones de los tres
huecos para poder avanzar sin transcribir audio localmente. Completan enlaces
conceptuales, no garantizan recuperar cada tema o ejemplo del tramo ausente.
En las clases 20 y 21 hay evidencia clara sobre los temas de entrada y salida.
En la clase 25, el segundo ejercicio se desarrolla únicamente como ciclo
hipotético: la trayectoria isotérmica B→C es una hipótesis añadida.
La cobertura documental permanece en 35/38; `segmentos.jsonl` no contiene
texto inferido ni marcas de tiempo inventadas.

La parte 2 de la clase 19 aparecía como `5/2` en el inventario plano traducido.
Los metadatos individuales la identifican correctamente como `2/5`. Se utiliza
ese título, conservando la respuesta inicial en `../subtitulos/`.

Los VTT originales permanecen intactos. No se ha revisado todo el audio ni la
pizarra. Se revisaron los pasajes conceptuales y ejemplos incluidos en la edición;
no se afirma una corrección manual palabra por palabra de las transcripciones
extensas. La revisión ortográfica automática es deliberadamente conservadora.

Las demostraciones editoriales aclaran hipótesis que el habla puede dejar
implícitas. No se atribuyen al profesor los desarrollos añadidos: por ejemplo,
la resolución de la moneda sobre el hielo y la reconstrucción por estados de
la entropía de las dos cámaras están identificadas como tales.

## Uso en la plataforma

1. Tomar `clases/` y los apartados de `base-conocimiento.json` como base de la
   explicación; usar `segmentos.jsonl` para volver al contexto del video.
2. Mantener las referencias por clase, parte y minuto en los datos editoriales.
3. Se pueden usar los puentes inferidos como explicaciones editoriales, conservando
   su identificación y sus hipótesis. No atribuirlos al profesor como contenido
   verificado del video ausente. Audio, pizarra o notas permitirían cotejarlos.
4. Los apartados con `review` describen una limitación concreta. El ciclo propuesto
   para la clase 25 sirve como ejemplo editorial bajo las hipótesis declaradas;
   no como solución confirmada del ejercicio original.
5. Adaptar los módulos JSON y sus fuentes didácticas, no editar solo el HTML
   generado. El mapa está en `COBERTURA.md`. El contenido ya se integra localmente
   en `../plataforma/dist/clase-18.html` a `clase-25.html`, siguiendo su orden y
   conservando las ampliaciones anteriores como consulta por temas. La publicación
   remota no forma parte de esa comprobación local.

Se mantiene la convención del curso: Q positivo hacia el sistema y W positivo
cuando el sistema trabaja. Se normaliza la densidad como rho, aunque el dictado
use “delta”. C_V,m y C_p,m son capacidades molares; c es calor específico por masa.
En conversiones se distinguen las lecturas numéricas T_C, T_K y T_F, sin volver
a la notación ambigua de temperatura dividida entre unidad.

## Regenerar y comprobar

```bash
python3 conocimiento/generar.py
python3 conocimiento/verificar.py
```

`editorial.py` contiene los textos conceptuales editables; `reconstrucciones.py`,
los puentes inferidos y su evidencia. `generar.py` procesa
los archivos locales, sin red ni instalaciones. Si se incorporan subtítulos que
faltan, primero actualizar `subtitulos/indice.json`; después revisar también los
apartados editoriales que mencionan huecos y retirar o revisar la reconstrucción
correspondiente. El generador detiene la ejecución si aparece una pista real
para una parte que aún figura como reconstrucción.

## Contraste de referencias

- [BIPM: historia del kelvin](https://www.bipm.org/en/history-si/kelvin): permite
  distinguir la calibración histórica mediante el punto triple de la definición actual.
- [NIST: realización del kelvin](https://www.nist.gov/si-redefinition/kelvin/kelvin-present-realization):
  confirma la definición mediante la constante de Boltzmann.
- [OpenStax: entropía y expansión libre](https://openstax.org/books/university-physics-volume-2/pages/4-7-entropy-on-a-microscopic-scale):
  contraste puntual del ejemplo de expansión libre.
- Las extracciones locales de Sears y Figueroa permanecen en `../investigacion/`;
  las comprobaciones algebraicas de los ejemplos se ejecutan con `verificar.py`.
