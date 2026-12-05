# Comparación e integración de las clases

El recorrido anterior agrupaba 24 lecciones en cuatro módulos. Después de
hidrostática, completaba calor y primera ley antes de presentar el gas ideal y
su modelo molecular. Ese orden se conserva únicamente en la consulta temática;
la portada, la navegación principal y los botones anterior/siguiente de las
clases siguen ahora la secuencia 18–25 de los TXT.

| Clase | Situación anterior | Integración y orden de lectura |
|---|---|---|
| 18 | Densidad, presión, equilibrio, manometría, Pascal y Arquímedes repartidos en seis lecciones. | Texto completo en ese orden; atmósfera compresible después de deducir la ecuación hidrostática. Práctica complementaria de manometría. |
| 19 | Flotación y carga con ejemplos propios; no estaban el iceberg ni el problema de la moneda. | Peso–empuje, iceberg, bloque en agua y aceite, varilla oscilante y hielo con moneda. Se conserva la práctica de carga con francobordo. |
| 20 | Gas ideal y teoría cinética aparecían después de toda la primera ley. Dilatación sin desarrollo propio. | Termometría, escalas, puente inferido de equilibrio y dilatación, mol, gas ideal, trabajo isotérmico y presión molecular. Práctica de masa, moles y presión. |
| 21 | Calor y cambios de fase precedían al modelo molecular de temperatura. | Repaso de dilatación y trabajo, puente inferido, temperatura microscópica, calor, equivalente mecánico y calor latente. Práctica de hielo y calorímetro. |
| 22 | Grados de libertad y capacidades separados de primera ley y procesos. | Capacidades y grados activos, primera ley, expansión libre frente a reversible, ejercicio I–F y deducción adiabática. Se enlazan las ampliaciones sobre Mayer y capacidades variables. |
| 23 | Enunciados de la segunda ley antes de construir Carnot. | Dirección, reversibilidad, balance de motor y refrigerador, Carnot, enunciados y rendimiento máximo. Práctica del ciclo de Carnot de la guía. |
| 24 | Definición y balances de entropía en dos lecciones separadas. | De Carnot a entropía, sistema y entorno, expansión libre, máquinas imposibles, fusión y contacto térmico. Práctica de auditoría de un motor. |
| 25 | Sin clase de cierre con estos caminos y las dos cámaras. | Estados, caminos A/B, límite del enunciado ausente y ciclo inferido, dos cámaras y corrección de entropía. Práctica adicional de procesos del gas ideal. |

## Cobertura verificable

- Los 42 apartados conceptuales aparecen completos y en el orden de sus TXT
  dentro de ocho páginas `dist/clase-*.html`.
- Los puentes inferidos aparecen después del apartado 2 en las clases 20 y 21,
  y del apartado 4 en la clase 25. Sus hipótesis y límites permanecen visibles.
- Se conservan los 24 temas, 121 registros del formulario, laboratorios,
  recomendaciones y ejercicios. Cada tema enlaza a sus apartados de clase.
- Ocho ejercicios existentes se incorporan como práctica complementaria.
- Diez figuras nuevas: atmósfera, iceberg, bloque en dos líquidos, varilla,
  hielo y moneda, termómetro de gas, dilatación, caminos A/B, ciclo inferido y
  dos cámaras. Se reutilizan otras figuras de la guía donde resultan adecuadas.
- La cobertura de subtítulos sigue siendo 35/38. Las reconstrucciones no se
  presentan como palabras ni diagramas recuperados del profesor.

`qa/course-coverage.json` relaciona cada apartado con su página, figura, huella
del texto original y temas complementarios. `qa/course.mjs` coteja los 196
bloques de texto, incluyendo las reconstrucciones, sus ecuaciones y el orden;
también comprueba descargas, búsqueda y progreso. Las traducciones explícitas a
TeX están en `content/course_math.py`, acompañadas por el texto fuente esperado.

## Regeneración y límites de comprobación

Los textos se editan en `conocimiento/editorial.py` y `reconstrucciones.py`,
no en el HTML generado. Después se regenera el conocimiento y se construye la
plataforma. Los temas ampliados siguen en `dist/modulos/*.json` y sus generadores.

La integración está construida localmente. Pasaron las comprobaciones de
contenido, matemáticas, enlaces y comportamiento DOM. Las figuras se inspeccionaron
renderizadas con librsvg. Chrome no pudo iniciarse por la restricción de sockets
del entorno; el layout final en navegador no se declara verificado. No se realizó
una publicación remota.
