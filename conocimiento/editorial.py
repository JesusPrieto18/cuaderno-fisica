"""Edición conceptual basada en las clases. No es transcripción literal.

Cada apartado identifica los videos y tramos que lo motivan. Las condiciones
matemáticas y correcciones se hacen explícitas, sin atribuirlas literalmente
al profesor. Los huecos de subtítulos se distinguen de los puentes didácticos
inferidos que el generador añade desde reconstrucciones.py.
"""
CLASSES = {}


def clase(number, title, sections):
    CLASSES[number] = {'title': title, 'sections': sections}


def section(title, refs, text, review=None):
    return {'title': title, 'references': [dict(video_id=v, start=a, end=b) for v, a, b in refs],
            'text': text.strip(), 'review': review}


clase(18, 'Fluidos, densidad y equilibrio hidrostático', [
section('Qué caracteriza a un fluido', [('53pcFWQnq5g','04:00','17:00')], '''
Un fluido puede ser líquido o gas. Se deforma de manera continua bajo un esfuerzo cortante sostenido. En reposo, el modelo de fluido simple utilizado aquí no sostiene esfuerzos tangenciales: las fuerzas de contacto son normales a las superficies. Esto no significa que un fluido en movimiento carezca de viscosidad.

La densidad local relaciona una pequeña masa con el volumen que ocupa: rho = dm/dV. La densidad media es rho_media = m/V. Si la densidad es uniforme, ambas coinciden. En el modelo de medio continuo, el elemento es pequeño respecto del sistema pero contiene muchas moléculas.

Los líquidos se aproximan como incompresibles en los problemas del curso; la densidad de un gas puede variar mucho con presión y temperatura. Como referencia aproximada, rho_agua = 1000 kg/m³ = 1 g/cm³. No se adopta el dato verbal dudoso sobre la densidad del granito: debe consultarse una tabla con condiciones especificadas.
'''),
section('Presión y fuerzas sobre una superficie', [('53pcFWQnq5g','18:00','24:00')], '''
La presión es un escalar: p = dF_normal/dA. Su unidad SI es el pascal, 1 Pa = 1 N/m². La fuerza sí tiene dirección. Sobre una superficie de un cuerpo cuya normal n apunta hacia el fluido, la fuerza ejercida por el fluido es dF = -p n dA.

Para presión uniforme y superficie plana, el módulo de la fuerza normal es F = pA. Si la presión varía a lo largo de la superficie, hay que integrar. La presión atmosférica local no es una constante universal; se usa el valor medido o el dato del problema.
'''),
section('Deducción de la ecuación hidrostática', [('53pcFWQnq5g','24:00','30:04'),('27Y-z3osRhQ','00:00','08:00')], '''
Considérese una lámina horizontal de fluido de área A y espesor dh. Elegimos h positivo hacia abajo. El equilibrio vertical exige que la fuerza ascendente en la cara inferior compense la fuerza descendente superior y el peso:

  (p + dp)A - pA = rho g A dh.
  dp/dh = rho g.

Si rho y g son constantes, integrar desde h = 0 hasta h da p(h) = p(0) + rho g h. Si se usa una coordenada z positiva hacia arriba, la misma ley se escribe dp/dz = -rho g. El cambio de signo corresponde a la elección del eje.

La presión crece con la profundidad porque el fluido inferior debe sostener el peso situado encima. A igual altura, dos puntos del mismo fluido conectado y en equilibrio tienen la misma presión. Si hay capas de distinta densidad, la integración se hace por tramos; no se usa una sola densidad para todo el recorrido.
'''),
section('Modelo de atmósfera compresible', [('27Y-z3osRhQ','15:00','27:00')], '''
El curso propone como hipótesis rho/rho_0 = p/p_0. Con z positivo hacia arriba y g constante:

  dp/dz = -(rho_0 g/p_0)p.
  dp/p = -(rho_0 g/p_0) dz.
  ln(p/p_0) = -(rho_0 g/p_0)z.
  p(z) = p_0 exp[-rho_0 g z/p_0].

La disminución exponencial es una consecuencia de ese modelo. No describe automáticamente cualquier atmósfera. Para un gas ideal de composición fija, la proporcionalidad rho ∝ p corresponde a temperatura constante. A alturas pequeñas puede despreciarse la diferencia de presión del gas si es pequeña frente a las presiones relevantes del problema.
'''),
section('Manómetros y líquidos inmiscibles', [('jVGD8LU9ohA','00:00','02:14'),('Xe5jKCR3y5c','00:00','11:00')], '''
En un tubo en U se recorre el líquido desde una presión conocida hasta la desconocida. Al bajar una altura h se suma rho g h; al subir se resta. La diferencia de altura se mide verticalmente, aunque el tubo esté inclinado o tenga una forma irregular.

Si el gas empuja hacia abajo el nivel de su rama, p_gas - p_atm = rho g h. Si ocurre la situación contraria, cambia el signo. No conviene memorizar un signo sin dibujar los niveles.

Con dos líquidos inmiscibles abiertos a la misma presión exterior y columnas referidas al mismo nivel de comparación, rho_1 g h_1 = rho_2 g h_2. Por tanto rho_1/rho_2 = h_2/h_1. El líquido más denso necesita una columna más corta para producir la misma diferencia de presión. No deben igualarse presiones de puntos cualesquiera solo porque pertenezcan al mismo dibujo.
'''),
section('Pascal y Arquímedes', [('Xe5jKCR3y5c','14:00','30:17'),('JRl6R56IWN4','00:00','02:03')], '''
Pascal: al aumentar la presión aplicada a un líquido confinado, ese incremento se transmite al resto del líquido al restablecerse el equilibrio, bajo la aproximación de incompresibilidad. La propagación física tarda un tiempo; el modelo estático no describe el transitorio.

Arquímedes puede deducirse imaginando un volumen de fluido en reposo. Las fuerzas del fluido exterior compensan el peso de ese volumen. Al reemplazarlo por un cuerpo con la misma frontera sumergida, las presiones exteriores producen la misma resultante:

  E = rho_fluido g V_desplazado, dirigida hacia arriba.

Para flotación libre en equilibrio, sin otras fuerzas verticales, E = mg: se equilibra el peso TOTAL del cuerpo, no el peso de su parte sumergida. Si E > mg, la resultante inicial es ascendente; si E < mg, es descendente.

Corrección conceptual: la línea de acción del empuje pasa por el centro del volumen desplazado cuando la densidad del fluido es uniforme. No coincide necesariamente con el centro de masa del cuerpo, incluso si el cuerpo está totalmente sumergido. Si la densidad del fluido varía, debe considerarse el peso de la distribución de fluido desplazada.
'''),
])

clase(19, 'Arquímedes, flotación y ejemplos', [
section('Separar peso, empuje y volumen sumergido', [('6m0lW2qI1bU','14:00','30:01'),('uwbC5XCwzho','00:00','15:00')], '''
El empuje es el peso del fluido desplazado: E = rho_f g V_s. No es el peso del objeto ni el de su fracción sumergida. El peso del objeto homogéneo es P = rho_c g V_c. La condición de equilibrio libre es E = P.

Al igualar y cancelar g, se obtiene V_s/V_c = rho_c/rho_f. Una fracción sumergida menor que uno requiere una densidad media del cuerpo menor que la del fluido. En cuerpos huecos se usa la masa total dividida entre el volumen exterior que desplaza fluido, siempre que no entre líquido en la cavidad.

Para un prisma de sección constante A, altura H y profundidad sumergida x, V_c = AH y V_s = Ax. Por tanto x = (rho_c/rho_f)H. Las fuerzas adicionales —cables, apoyos o cargas— deben incluirse en el balance antes de utilizar esta relación.
'''),
section('Ejemplo del iceberg', [('uwbC5XCwzho','16:00','23:00')], '''
El ejemplo usa rho_hielo = 0,92 g/cm³ y rho_mar = 1,03 g/cm³. Son datos aproximados del ejercicio, no constantes exactas de todos los hielos y mares.

  V_s/V_total = 0,92/1,03 ≈ 0,893.
  V_emergido/V_total = 1 - 0,893 ≈ 0,107.

Aproximadamente el 89,3 % del volumen está sumergido y el 10,7 % emerge. Esta es una proporción de volúmenes; no implica que el 10,7 % de cualquier altura medida quede fuera del agua en una forma irregular.
'''),
section('Un bloque en agua y en aceite', [('uwbC5XCwzho','23:00','30:06'),('Gill5kVnqBg','00:00','00:36')], '''
El mismo bloque flota en agua con 2/3 de su volumen sumergido y en aceite con 0,90. Aplicar el equilibrio por separado:

  rho_bloque = (2/3)rho_agua.
  rho_bloque = 0,90 rho_aceite.
  rho_aceite = [(2/3)/0,90]rho_agua ≈ 0,741 rho_agua.

Si se toma rho_agua = 1000 kg/m³, se obtiene rho_bloque ≈ 667 kg/m³ y rho_aceite ≈ 741 kg/m³. Hay más volumen sumergido en el aceite porque es menos denso que el agua.
'''),
section('Oscilaciones de una varilla flotante', [('8hEYXVX2wKE','01:00','23:00')], '''
La varilla tiene sección constante A, longitud total L_0 y densidad rho_c; flota verticalmente en un líquido de densidad rho_f. La longitud sumergida de equilibrio es L = (rho_c/rho_f)L_0.

Si se la hunde una distancia x medida hacia abajo, el empuje aumenta en rho_f g A x. Como el peso y el empuje inicial ya se compensaban:

  m d²x/dt² = -rho_f g A x.
  d²x/dt² + omega² x = 0.
  omega = sqrt(rho_f g A/m).
  Periodo = 2 pi sqrt[m/(rho_f g A)].

Es un modelo de oscilación vertical que desprecia disipación, masa de fluido arrastrada y cambios de orientación. La sección que cruza la superficie debe permanecer constante durante el desplazamiento; no sirve para movimientos que sumergen completamente la varilla o la sacan del líquido. En un líquido real se amortigua el movimiento, como advierte la clase.
'''),
section('Hielo que se derrite y pregunta de la moneda', [('8hEYXVX2wKE','23:00','30:06'),('gw88Xvt4TCU','00:00','03:11')], '''
Un hielo de masa m que flota en agua desplaza un volumen V_s = m/rho_agua. Al derretirse produce exactamente esa masa de agua, cuyo volumen es m/rho_agua. Por tanto el nivel no cambia en el modelo que desprecia dilatación y cambios de densidad del agua. No debe extenderse automáticamente a hielo flotando en otro líquido.

La clase deja planteada la variante con una moneda encima del hielo. Resolución editorial del ejercicio propuesto: si la moneda acaba hundiéndose y rho_moneda > rho_agua, antes contribuía al desplazamiento con m_moneda/rho_agua y después desplaza m_moneda/rho_moneda. El segundo volumen es menor, por lo que baja el nivel. Esto es una deducción añadida, no una respuesta transcrita del profesor.
'''),
])

clase(20, 'Temperatura, gas ideal y modelo molecular', [
section('Descripción macroscópica y medición de temperatura', [('3Kmdc6bGeJU','08:00','28:00')], '''
Un sistema macroscópico contiene demasiadas partículas para seguirlas individualmente. La termodinámica describe estados mediante magnitudes como presión, volumen y temperatura. La teoría cinética relaciona esas magnitudes con un modelo de partículas.

La sensación de frío o calor depende de la experiencia previa del observador y del intercambio de energía con la piel. Para medir se elige una propiedad termométrica reproducible, por ejemplo la longitud de una columna de líquido o la presión de un gas a volumen constante, y se la calibra.

La clase presenta la calibración histórica del termómetro de gas con el punto triple del agua: T ≈ (273,16 K)(p/p_triple), bajo condiciones de volumen fijo y gas suficientemente diluido. El cociente de presiones es adimensional. Esta es una explicación de una realización termométrica, no la definición actual del kelvin.

Actualización editorial verificada con BIPM/NIST: desde 2019 el kelvin se define fijando la constante de Boltzmann. El punto triple conserva su importancia como referencia experimental. No se presenta la definición histórica como vigente.
'''),
section('Corrección de las escalas y límites de la cobertura', [('3Kmdc6bGeJU','26:00','30:12')], '''
En este tramo, los subtítulos confunden el desplazamiento Celsius–kelvin con el valor del punto triple. Para la plataforma se adoptan estas relaciones corregidas entre las lecturas numéricas T_C, T_K y T_F de los termómetros:

  T_K = T_C + 273,15.
  T_F = (9/5)T_C + 32.
  T_C = (5/9)(T_F - 32).

La fusión del agua pura a presión atmosférica se aproxima por 0 °C, equivalente a 273,15 K. El punto triple está aproximadamente a 273,16 K, o 0,01 °C, y tiene otra presión. El kelvin se escribe K, sin signo de grado. Para diferencias, un incremento de 1 K tiene la misma magnitud que uno de 1 °C.

La parte 2/5 no tiene subtítulos recuperados. El apéndice ofrece una reconstrucción didáctica de equilibrio térmico, dilatación y gas ideal, identificada como inferencia. La dilatación aparece retomada en la clase 21, que sirve como fuente explícita de ese repaso.
'''),
section('Mol, masa molar y ecuación de estado', [('wuKpEqa1_dg','00:00','02:00'),('Jifip8xcG88','00:00','04:00')], '''
Conviene separar cuatro cantidades: N es el número de partículas; n, la cantidad de sustancia en moles; m, la masa total; y M, la masa molar. Sus relaciones son N = n N_A y n = m/M. N_A es la constante de Avogadro. Si M se expresa en kg/mol, m debe expresarse en kg.

La ecuación de estado del gas ideal es pV = nRT = N k_B T, con R = N_A k_B. Aquí T es temperatura absoluta, p es presión absoluta y V es el volumen ocupado por el gas. En unidades SI puede usarse R ≈ 8,314 J/(mol K).

La masa molecular relativa es adimensional; la masa de una molécula y la masa molar tienen unidades diferentes. Se corrigen expresiones orales como “peso molecular” cuando lo que se utiliza en una división de masas es M.
'''),
section('Trabajo durante una expansión isotérmica', [('Jifip8xcG88','04:00','14:00')], '''
Un pistón de área A que se desplaza dx cambia el volumen en dV = A dx. En el límite cuasiestático con equilibrio mecánico, el trabajo realizado por el gas es delta W = p dV.

Para n constante y temperatura T constante, p = nRT/V. Entonces:

  W = integral de V_i a V_f de (nRT/V)dV
    = nRT ln(V_f/V_i).

La expansión da W > 0; la compresión, W < 0. El trabajo es el área con signo bajo la curva en el plano p–V. Esta expresión presupone una evolución para la que la presión del gas representa la presión de frontera. No debe aplicarse a la expansión libre contra vacío, que no realiza trabajo de frontera.
'''),
section('Deducción microscópica de la presión', [('Jifip8xcG88','17:00','30:26'),('ioYC25q2hFY','00:00','06:29')], '''
El modelo considera muchas moléculas de masa m_0, volumen propio despreciable, movimiento aleatorio y choques elásticos con las paredes. En equilibrio no hay una dirección espacial preferida.

En una caja cúbica de lado L, una molécula con componente v_x entrega a una pared un impulso de módulo 2m_0|v_x|. El intervalo entre impactos sucesivos contra esa misma pared es 2L/|v_x|. La fuerza media de esa molécula sobre la pared es m_0 v_x²/L. Dividir entre L² y sumar las N moléculas da:

  p = (m_0/V) suma(v_x²).
  <v_x²> = <v_y²> = <v_z²> = <v²>/3.
  p = (N m_0/3V)<v²> = (rho/3)<v²>.

Al comparar pV con N k_B T se obtiene (1/2)m_0<v²> = (3/2)k_B T. La energía cinética media TRASLACIONAL es proporcional a la temperatura absoluta. No se debe confundir <v²> con <v>² ni con la velocidad media vectorial, que puede ser cero aunque la presión no lo sea.
'''),
])

clase(21, 'Temperatura microscópica, calor y cambios de fase', [
section('Repaso de dilatación y gas ideal', [('5ACMDGu_b7k','03:00','12:00')], '''
En el intervalo en que el coeficiente lineal alpha puede tomarse constante, una longitud inicial L_0 cambia según Delta L ≈ alpha L_0 Delta T, o L ≈ L_0(1 + alpha Delta T). Es una aproximación para variaciones moderadas, no una regla universal independiente del material o del estado.

Para un gas ideal con cantidad de sustancia fija se usa pV = nRT. Su buen funcionamiento es un modelo experimental aproximado, especialmente cuando la densidad es baja y se está lejos de la condensación. No todos los gases reales cumplen la relación con la misma precisión en cualquier situación.

El SI exige coherencia: p en Pa, V en m³, n en mol y T en K si se utiliza R en J/(mol K). Usar cm³ sin conversión altera el resultado por un factor de un millón.
'''),
section('Isotermas, presión y trabajo', [('5ACMDGu_b7k','12:00','30:03')], '''
Para T constante, pV = constante y la curva p(V) es una hipérbola. Para el mismo volumen, una isoterma de temperatura mayor tiene presión mayor. El gas puede realizar trabajo al desplazar un pistón, y el signo depende de si se expande o se comprime.

Una expansión isotérmica que realiza trabajo requiere intercambio de energía para mantener la temperatura del gas ideal. El montaje de la clase incluye contacto con una fuente térmica. Aislar por completo el sistema no garantiza una expansión isotérmica.

La parte 2/5 no tiene subtítulos recuperados. El apéndice enlaza el trabajo con el modelo molecular y añade una comparación isobárica como complemento editorial, sin atribuirla a ese video. Las clases 22 y 25 sí proporcionan referencias recuperadas para procesos isobáricos.
'''),
section('Interpretación cinética de la temperatura', [('aunTeAHOekg','00:00','02:27'),('f0c_x9KP0ng','00:00','09:00')], '''
Combinar pV = (N m_0/3)<v²> con pV = N k_B T permite interpretar la temperatura del gas ideal:

  <K_traslacional> = (1/2)m_0<v²> = (3/2)k_B T.
  K_traslacional,total = (3/2)nRT.
  v_rms = sqrt(<v²>) = sqrt(3RT/M).

A igual temperatura, moléculas de distinta masa tienen la misma energía cinética media traslacional; las más ligeras tienen mayor rapidez cuadrática media. No todas las moléculas tienen la misma rapidez.

La igualdad U = (3/2)nRT para la energía interna total corresponde al modelo de gas ideal monoatómico con solo traslación activa. Un gas con rotación o vibración tiene otros modos de almacenamiento de energía. La temperatura no es sinónimo de la energía interna total de cualquier cuerpo.
'''),
section('Calor y equivalente mecánico', [('f0c_x9KP0ng','09:00','20:00')], '''
El calor es transferencia de energía debida a una diferencia de temperatura. No es una sustancia que el cuerpo almacene. El cuerpo posee energía interna y puede cambiarla por calor o por trabajo.

La experiencia de agitación de Joule relaciona trabajo mecánico con calentamiento. Debe conservarse la distinción: agitar un líquido transfiere energía mediante trabajo, aunque el efecto observable sea un aumento de temperatura.

El curso usa aproximadamente 1 cal ≈ 4,18 J. Como convención editorial para las conversiones de los ejemplos se toma la caloría termoquímica: 1 cal = 4,184 J. No se mezclan ambas precisiones dentro de una misma cuenta.

Para una masa m, sin cambio de fase y bajo condiciones especificadas, Q = m c Delta T si c es aproximadamente constante. La capacidad calorífica del cuerpo es C = mc; la capacidad calorífica molar C_m satisface Q = n C_m Delta T y C_m = M c. En gases debe indicarse si el proceso mantiene presión o volumen constantes.
'''),
section('Calor latente y separación de etapas', [('f0c_x9KP0ng','20:00','29:00')], '''
Durante una transición de fase de una sustancia pura en equilibrio a presión fija, puede entrar energía sin aumentar la temperatura. Para fundir una masa m se usa Q = m L_f; para vaporizarla, Q = m L_v. En los cambios inversos, el sistema cede esa energía.

Datos aproximados dictados en la clase: L_f del hielo ≈ 79,6 cal/g y L_v del agua ≈ 539 cal/g, en las condiciones correspondientes al cambio de fase. Usando 4,184 J/cal, equivalen a unos 333 J/g y 2255 J/g. La cifra oral “320 J” para la fusión es un redondeo demasiado impreciso y no se reutiliza como dato de cálculo.

Se distingue 273,15 K, aproximación habitual para la fusión del hielo a presión atmosférica, de los 273,16 K del punto triple. No se identifica el punto triple con 0 °C.

Para un problema que combina calentamiento y cambio de fase, separar etapas: calentar dentro de la fase inicial, completar la transición y después calentar la fase final. No debe aplicarse Q = mc Delta T al tramo de transición ni usar L para una variación ordinaria de temperatura.
'''),
])

clase(22, 'Capacidades caloríficas y primera ley', [
section('Grados de libertad y capacidades molares', [('dX8yJO3ySYI','16:00','30:10'),('2ZUxWgl1yuU','00:00','11:00')], '''
En el régimen clásico, cada grado de libertad cuadrático activo aporta (1/2)k_B T por molécula. Para f grados activos, el modelo da U = (f/2)nRT y C_V,m = (f/2)R.

Un gas ideal monoatómico tiene tres grados traslacionales: U = (3/2)nRT y C_V,m = (3/2)R. Para una molécula diatómica lineal, en el intervalo donde son activas la traslación y dos rotaciones pero no la vibración, f ≈ 5 y C_V,m ≈ (5/2)R. Las capacidades pueden cambiar con la temperatura al activarse otros modos; los valores no se aplican a todo régimen ni a sólidos y líquidos por simple analogía.

C_V,m y C_p,m se expresan en J/(mol K). El calor específico por masa se expresa en J/(kg K). Para evitar la ambigüedad oral entre C y c, aquí los subíndices identifican también la base molar.
'''),
section('Primera ley y convención de signos', [('2ZUxWgl1yuU','11:00','25:00'),('wNxbdohj65M','00:00','10:00')], '''
Se adopta la convención de la clase: Q > 0 si entra calor al sistema y W > 0 si el sistema realiza trabajo sobre el entorno. Entonces:

  Q = Delta U + W; equivalentemente, Delta U = Q - W.

U es función de estado: su diferencia depende de los estados inicial y final. Q y W dependen del proceso. No son propiedades almacenadas en un estado. Dos caminos entre los mismos estados tienen el mismo Delta U y pueden tener distintos Q y W.

En un ciclo, Delta U = 0, por lo que Q_neto = W_neto. El área encerrada en el plano p–V representa el trabajo neto cuando el recorrido corresponde a estados y presiones de frontera bien definidos.

Para un gas ideal, dU = n C_V,m(T)dT. Si C_V,m es constante, Delta U = n C_V,m(T_f-T_i). Escribir U = n C_V,m T presupone además una elección de referencia; la relación físicamente necesaria para los ejercicios es la de diferencias de energía.
'''),
section('Expansión libre frente a isotérmica reversible', [('2ZUxWgl1yuU','25:00','29:59'),('IAvvTAm-IEY','00:00','02:49'),('wNxbdohj65M','00:00','04:00')], '''
En una expansión libre hacia el vacío dentro de un recipiente aislado, p_exterior = 0 y no se realiza trabajo de frontera: W = 0. Como Q = 0, la primera ley da Delta U = 0. Para un gas ideal, la temperatura final coincide con la inicial.

Eso no convierte al proceso en una isoterma reversible. Durante la expansión no tiene por qué existir una presión uniforme del gas ni una sucesión de estados de equilibrio. Solo se comparan los estados inicial y final.

Una expansión isotérmica reversible entre los mismos volúmenes tiene W = nRT ln(V_f/V_i) y Q = W. Ambas pueden conectar los mismos estados del gas ideal, pero intercambian cantidades diferentes de calor y trabajo.
'''),
section('Ejemplo de dos caminos entre I y F', [('wNxbdohj65M','10:00','26:00')], '''
Por el camino I–A–F entran 50 cal y el gas realiza 20 cal de trabajo. Así, U_F-U_I = 30 cal.

Por I–B–F entran 36 cal. Como los extremos son los mismos, W_IBF = 36-30 = 6 cal. Para volver de F a I por la trayectoria curva se da W_FI = -13 cal, de modo que Q_FI = -30-13 = -43 cal: el sistema entrega 43 cal al entorno.

El ejercicio también da U_I = 10 cal y U_B = 22 cal. Entonces U_F = 40 cal. Como B–F ocurre a volumen constante, todo el trabajo de 6 cal del camino I–B–F corresponde a I–B. Resulta Q_IB = (22-10)+6 = 18 cal y Q_BF = 40-22 = 18 cal.

La solución se obtiene combinando datos del proceso con diferencias de una función de estado. No hace falta inventar coordenadas numéricas del diagrama que no se hayan suministrado.
'''),
section('Procesos y deducción de la adiabática reversible', [('wNxbdohj65M','26:00','30:20'),('yk9dRsYytGU','00:00','12:08')], '''
Isócoro: V constante, W = 0 y Q = Delta U. Isobárico cuasiestático: p constante, W = p(V_f-V_i). Isotérmico para gas ideal: T constante, Delta U = 0. Adiabático: Q = 0; si el gas realiza trabajo, disminuye su energía interna.

Para un gas ideal en una adiabática reversible con capacidades molares constantes:

  0 = n C_V,m dT + p dV.
  p dV + V dp = nR dT, a partir de pV = nRT.
  C_V,m V dp + (C_V,m + R)p dV = 0.
  dp/p = -gamma dV/V, con gamma = (C_V,m + R)/C_V,m.
  pV^gamma = constante.

También TV^(gamma-1) = constante. Con C_p,m - C_V,m = R, gamma = C_p,m/C_V,m. Estas leyes de potencia no se deducen para cualquier proceso adiabático irreversible. En particular, la expansión libre aislada no sigue esa curva.
'''),
])

clase(23, 'Segunda ley, máquinas y ciclo de Carnot', [
section('Dirección natural y reversibilidad', [('L1qtr1WczZs','02:00','30:20'),('3uf3pwbxAFo','00:00','03:00')], '''
La primera ley impone conservación de energía, pero por sí sola no determina qué procesos ocurren espontáneamente. Dos cuerpos a distinta temperatura intercambian calor hasta acercarse al equilibrio; el proceso inverso no aparece espontáneamente al separarlos.

Un proceso reversible es un límite ideal que permite restituir sistema y entorno sin dejar cambios netos. Evolucionar lentamente y pasar cerca del equilibrio es necesario en los ejemplos mecánicos del curso, pero la lentitud por sí sola no elimina la irreversibilidad. Una expansión libre realizada abriendo muy lentamente una llave sigue siendo irreversible.

En procesos reales, fricción y diferencias finitas de presión o temperatura pueden generar irreversibilidad. No debe dibujarse una trayectoria de equilibrio del gas durante una expansión libre solo porque sus estados extremos estén en una misma isoterma.
'''),
section('Balance de una máquina térmica y de un refrigerador', [('3uf3pwbxAFo','03:00','18:00')], '''
Para evitar confundir calores con signo y magnitudes positivas, se definen Q_h > 0 como calor recibido de la fuente caliente y Q_c > 0 como magnitud del calor entregado a la fuente fría. En un ciclo motor:

  W_salida = Q_h - Q_c.
  eta = W_salida/Q_h = 1 - Q_c/Q_h.

El calor neto hacia el fluido de trabajo es Q_h-Q_c. El rendimiento térmico no es igual al cociente entre cualquier calor y cualquier trabajo.

En el refrigerador se suministra trabajo W_entrada para retirar Q_c de la fuente fría y entregar Q_h a la caliente: Q_h = Q_c + W_entrada. Como extensión editorial para la página, el coeficiente de operación frigorífico se define COP_R = Q_c/W_entrada; no se confunde con eta y puede ser mayor que uno.
'''),
section('Construcción del ciclo de Carnot', [('3uf3pwbxAFo','03:00','08:00'),('3uf3pwbxAFo','18:00','30:10'),('ZfU32AshW60','00:00','02:03')], '''
El ciclo motor reversible tiene cuatro tramos: expansión isotérmica a T_h, expansión adiabática hasta T_c, compresión isotérmica a T_c y compresión adiabática hasta recuperar T_h. Se cumple T_h > T_c > 0 y las temperaturas son absolutas.

Para gas ideal, las adiabáticas relacionan los volúmenes de modo que V_B/V_A = V_C/V_D. Las isotermas intercambian:

  Q_h = nRT_h ln(V_B/V_A).
  Q_c = nRT_c ln(V_C/V_D), como magnitud positiva.

Al dividir, los logaritmos se cancelan: Q_c/Q_h = T_c/T_h. Por tanto eta_Carnot = 1 - T_c/T_h. La razón de temperaturas debe escribirse fría/caliente; una vacilación verbal en la parte 3 no cambia este resultado.

El motor completo vuelve a su estado inicial. Una sola expansión isotérmica convierte Q en W, pero no constituye por sí sola un ciclo de Carnot ni una máquina cíclica completa.
'''),
section('Enunciados de Kelvin–Planck y Clausius', [('CP3qkFmcL3M','00:00','20:00')], '''
Kelvin–Planck: es imposible un dispositivo que opere cíclicamente y cuyo único resultado sea extraer calor de una sola fuente y convertirlo íntegramente en trabajo.

Clausius: es imposible un dispositivo cíclico cuyo único resultado sea transferir calor de una fuente fría a una caliente, sin aporte compensador de trabajo u otro cambio externo.

Las expresiones “cíclicamente” y “único resultado” son esenciales. Una expansión isotérmica de gas ideal con Delta U = 0 no viola Kelvin–Planck porque cambia el estado del gas. Un refrigerador real no viola Clausius porque consume trabajo.

La equivalencia se demuestra por contradicción: una máquina que violara uno de los enunciados podría acoplarse a una máquina permitida, compensando intercambios intermedios, para construir una máquina que violara el otro. Debe dibujarse el balance del conjunto y comprobar qué intercambios se cancelan.
'''),
section('Rendimiento máximo y temperatura absoluta', [('CP3qkFmcL3M','20:00','30:19'),('-AO8ZteQp_g','00:00','12:21')], '''
Todas las máquinas reversibles que operan entre las mismas dos temperaturas tienen el mismo rendimiento. Si una tuviera mayor rendimiento que otra, se podría usar su trabajo para hacer funcionar la otra a la inversa y producir un efecto prohibido por la segunda ley.

Una máquina irreversible que opera entre esas fuentes no puede superar el rendimiento reversible: eta_real <= eta_Carnot. El límite depende de las temperaturas de las fuentes, no del gas particular escogido para demostrarlo.

La relación Q_c/Q_h = T_c/T_h para intercambios reversibles permite construir una escala termodinámica independiente de la sustancia. El comentario informal de la clase sobre eficiencias típicas de máquinas no sustituye los datos de un dispositivo real: no se incorpora como especificación general.
'''),
])

clase(24, 'Entropía y balances entre sistema y entorno', [
section('De Carnot a una función de estado', [('yqJ4y-KnQms','10:00','30:33')], '''
Con calores algebraicos, un ciclo de Carnot reversible cumple Q_h/T_h + Q_frio/T_c = 0, donde Q_frio es negativo para el motor. Al descomponer un ciclo reversible en ciclos diferenciales se obtiene integral_cerrada(delta Q_rev/T) = 0.

Esto permite definir una función de estado S, llamada entropía:

  dS = delta Q_rev/T.
  S_f-S_i = integral reversible entre i y f de delta Q_rev/T.

T debe ser absoluta. La unidad de S es J/K. delta Q representa energía transferida durante un proceso y no el diferencial de una propiedad llamada calor. El subíndice “rev” impide usar indiscriminadamente el calor real de una evolución irreversible para calcular Delta S.
'''),
section('Entropía del sistema y entropía total', [('pgnrPdirimI','03:00','09:00')], '''
La entropía de un sistema puede aumentar, disminuir o permanecer constante. La condición de la segunda ley se aplica al conjunto aislado formado por sistema y entorno relevante:

  Delta S_total = Delta S_sistema + Delta S_entorno >= 0.

En un proceso reversible del conjunto, Delta S_total = 0; si hay irreversibilidad, es positiva. En un ciclo del fluido de trabajo, Delta S_fluido = 0 porque retorna al mismo estado, aunque la máquina real genere entropía en el conjunto.

Por tanto “adiabático” no significa automáticamente “isentrópico”, y “el sistema vuelve al estado inicial” no significa “la entropía total no aumenta”. Hay que definir la frontera antes de hacer el balance.
'''),
section('Expansión libre de un gas ideal', [('pgnrPdirimI','09:00','30:06')], '''
En la expansión libre aislada hacia el vacío, Q = 0, W = 0 y Delta U = 0. Para el gas ideal, T_f = T_i. Aunque el calor real sea cero, el cambio de entropía del gas no es cero.

Se calcula mediante otro camino, reversible, que una los mismos estados. Una expansión isotérmica reversible sirve porque S depende de los extremos:

  Delta S_gas = integral de (nRT/V)dV/T
             = nR ln(V_f/V_i) > 0 para V_f > V_i.

En la expansión libre aislada, el entorno no intercambia calor y Delta S_total = Delta S_gas. En la expansión isotérmica reversible alternativa, el entorno cede calor y tiene Delta S_entorno = -nR ln(V_f/V_i); el total es cero. No son el mismo proceso, aunque coincidan los estados extremos del gas.
'''),
section('La entropía descarta máquinas imposibles', [('0FH7cGrWs-s','00:00','13:00')], '''
Un refrigerador hipotético que transfiriese una cantidad Q desde T_c hasta T_h sin trabajo produciría Delta S_total = Q/T_h - Q/T_c. Como T_h > T_c, ese cambio es negativo: viola la segunda ley.

Un motor cíclico que transformase íntegramente en trabajo el calor Q extraído de una única fuente a T_h dejaría Delta S_total = -Q/T_h. El fluido vuelve a su estado inicial y no compensa esa disminución. Así se recuperan los enunciados de Clausius y Kelvin–Planck mediante un mismo criterio.

Estos balances no autorizan a asignar una entropía Q/T a un flujo de trabajo mecánico. La entropía que cruza una frontera por transferencia térmica debe asociarse al intercambio de calor y a la temperatura de esa frontera.
'''),
section('Fusión reversible y contacto entre cuerpos', [('0FH7cGrWs-s','13:00','30:25')], '''
Para fundir reversiblemente una masa m de hielo en condiciones de coexistencia de fases a temperatura T_fusion, Delta S_hielo = m L_f/T_fusion. Se usa T en K, no el número cero de la escala Celsius. El entorno que cede ese mismo calor a esa temperatura pierde igual entropía en el límite reversible. Este es un balance de transferencia, no la afirmación de que una mezcla aislada hielo–agua se funda sola sin aporte energético.

Para dos cuerpos sin cambios de fase dentro de un recinto aislado, con capacidades C_1 = m_1 c_1 y C_2 = m_2 c_2 constantes, la conservación de energía da:

  T_final = (C_1 T_1 + C_2 T_2)/(C_1+C_2).

La parte disponible termina al preparar el cálculo de entropía de la mezcla. Como desarrollo editorial del método explicado antes, Delta S_total = C_1 ln(T_final/T_1) + C_2 ln(T_final/T_2), usando temperaturas absolutas. Para temperaturas iniciales diferentes, este resultado es positivo; es cero cuando ya eran iguales. No se atribuye esta última evaluación a un tramo no recuperado.
'''),
])

clase(25, 'Problemas integradores de termodinámica', [
section('Cómo resolver un proceso por tramos', [('V_hCFD-yr0M','00:00','07:00')], '''
El ejemplo parte de n = 1 mol de gas ideal monoatómico en (p_0,V_0,T_0) y termina en (2p_0,2V_0,T_f). La ecuación de estado fija T_f = 4T_0. Antes de integrar, hay que determinar los estados intermedios de cada camino y elegir la convención Q > 0 hacia el gas y W > 0 realizado por él.

Las cantidades de estado Delta U y Delta S deben coincidir entre caminos con los mismos extremos. Q y W se calculan por cada tramo. Se utiliza C_V,m = (3/2)R y C_p,m = (5/2)R para el modelo monoatómico.
'''),
section('Camino A: expansión isotérmica y calentamiento isócoro', [('V_hCFD-yr0M','07:00','17:00')], '''
Primero el volumen pasa de V_0 a 2V_0 a T_0 constante. El estado intermedio es (p_0/2,2V_0,T_0). Después se calienta a volumen constante hasta 4T_0 y presión 2p_0.

  W_A = nRT_0 ln 2.
  Delta U_A = n C_V,m(4T_0-T_0) = 3n C_V,m T_0.
  Q_A = nRT_0 ln 2 + 3n C_V,m T_0.
  Delta S_A = nR ln 2 + n C_V,m ln 4.

Para el gas monoatómico, Delta U_A = (9/2)nRT_0 y Delta S_A = 4nR ln 2. El calor que entra durante el tramo isócoro aumenta U; no realiza trabajo de frontera porque el volumen no cambia.
'''),
section('Camino B: compresión isotérmica y expansión isobárica', [('V_hCFD-yr0M','17:00','30:01')], '''
Primero se comprime a T_0 constante hasta duplicar p_0. El volumen intermedio es V_0/2. Luego se expande a presión constante 2p_0 hasta 2V_0 y 4T_0.

  W_isotermo = -nRT_0 ln 2.
  W_isobárico = 2p_0(2V_0 - V_0/2) = 3nRT_0.
  W_B = nRT_0(3 - ln 2).
  Q_B = -nRT_0 ln 2 + 3n C_p,m T_0.
  Delta U_B = 3n C_V,m T_0.
  Delta S_B = -nR ln 2 + n C_p,m ln 4.

Como C_p,m = C_V,m + R y ln 4 = 2 ln 2, Delta S_B = Delta S_A. También coincide Delta U, mientras Q y W difieren. Se corrige la frase aislada del subtítulo que llama a U “función de camino”: el contexto y el balance exigen función de estado.

Estos Delta S corresponden al gas. La entropía total depende además de cómo se realiza el intercambio con el entorno; no puede concluirse su reversibilidad solo con los estados extremos.
'''),
section('Ejercicio intermedio con enunciado incompleto', [('nf6yO4iNQiM','00:00','02:23')], '''
La parte 2/4 no tiene subtítulos recuperados. La parte 3 continúa un ejercicio anterior y menciona el calor de un tramo C–A a volumen constante. Puede conservarse la relación general Q_CA = n C_V,m(T_A-T_C), pero faltan el enunciado completo, los estados y el diagrama para resolver ese ejercicio con fiabilidad.

El apéndice propone un ciclo compatible con este fragmento, distinguiendo lo observado de las hipótesis añadidas. Esa solución puede usarse como ejemplo editorial condicionado; no como resolución confirmada del ejercicio del profesor. Cotejar el enunciado original con las notas del usuario sigue siendo necesario para atribuirle una solución concreta.
''', review='El ciclo del apéndice es hipotético; falta confirmar el enunciado y el diagrama originales.'),
section('Dos cámaras separadas por un pistón adiabático', [('HpmMt_jxrYc','01:00','22:00')], '''
El problema presenta dos cámaras A y B con n moles de gas cada una, inicialmente a p_0, V_0 y T_0. El volumen total de la caja es fijo, 2V_0. Un pistón adiabático separa las cámaras y se aporta calor a A. El calentamiento desplaza el pistón y comprime B hasta una presión p_f = (27/8)p_0.

Para hacer explícito el modelo se supone pistón sin fricción y evolución suficientemente lenta para mantener equilibrio mecánico; B sufre entonces una compresión adiabática reversible. Si C_V,m y gamma son constantes, definiendo r = p_f/p_0:

  V_Bf = V_0 r^(-1/gamma).
  T_Bf = T_0 r^((gamma-1)/gamma).
  V_Af = 2V_0 - V_Bf.
  T_Af = p_f V_Af/(nR).

El trabajo recibido por B es W_sobre_B = n C_V,m(T_Bf-T_0). Por la primera ley en A, Q_A = Delta U_A + W_por_A. Como el trabajo que sale de A entra en B, Q_A = n C_V,m[(T_Af-T_0)+(T_Bf-T_0)]. Para el conjunto rígido, el trabajo de la frontera interna se cancela.

No se fija un valor numérico de gamma que no esté confirmado en el enunciado. El resultado queda en función del parámetro y de los datos recuperados.
'''),
section('Corrección del cálculo de entropía de las cámaras', [('HpmMt_jxrYc','21:00','24:29')], '''
El dictado final de los subtítulos mezcla temperaturas y diferenciales de energía de A y B. Esa expresión no se toma como fórmula validada. Para un gas ideal con C_V,m constante, el cálculo por estados es:

  Delta S_A = n C_V,m ln(T_Af/T_0) + nR ln(V_Af/V_0).
  Delta S_B = n C_V,m ln(T_Bf/T_0) + nR ln(V_Bf/V_0).

B es adiabática reversible bajo las hipótesis anteriores, de modo que Delta S_B = 0. La entropía de los dos gases cambia en Delta S_A. Esto no incluye automáticamente la entropía de la fuente que aporta calor a A.

No se pueden sumar dos términos n C_V,m ln(T_f/T_0) omitiendo los cambios de volumen: aquí V_Af V_Bf no tiene por qué ser V_0². Esta es una reconstrucción editorial mediante la identidad de entropía del gas ideal; queda pendiente cotejar lo escrito en la pizarra para saber si el problema está en el reconocimiento de voz o en una simplificación de la exposición.
''', review='Fórmula reconstruida por estados; cotejar pizarra antes de atribuirla literalmente al profesor.'),
])

EXTERNAL_REFERENCES = [
    {'label': 'BIPM: historia y definición del kelvin', 'url': 'https://www.bipm.org/en/history-si/kelvin',
     'use': 'Distinguir calibración histórica por punto triple y definición actual; no sustituye la clase.'},
    {'label': 'NIST: realización del kelvin', 'url': 'https://www.nist.gov/si-redefinition/kelvin/kelvin-present-realization',
     'use': 'Verificación de la definición mediante la constante de Boltzmann.'},
    {'label': 'OpenStax: entropía y expansión libre', 'url': 'https://openstax.org/books/university-physics-volume-2/pages/4-7-entropy-on-a-microscopic-scale',
     'use': 'Contraste de la expansión libre del gas ideal y el aumento de entropía.'},
]
