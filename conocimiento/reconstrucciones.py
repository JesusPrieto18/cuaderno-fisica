"""Puentes didácticos autorizados por el usuario; nunca subtítulos recuperados."""

STATUS = 'reconstruccion_inferida_no_transcripcion'
LABEL = 'RECONSTRUCCIÓN DIDÁCTICA INFERIDA — NO TRANSCRIPCIÓN'


def evidence(video, start, end, observation):
    return dict(video_id=video, start=start, end=end, observation=observation)


RECONSTRUCTIONS = [
    dict(class_number=20, part=2, missing_video_id='oFp7vvhK0tk',
         status=STATUS,
         title='Equilibrio térmico, dilatación y paso al gas ideal',
         confidence='Alta para los temas de enlace; no determinada para el orden, los ejemplos y la extensión del video ausente.',
         evidence=[
             evidence('3Kmdc6bGeJU', '29:31', '30:12', 'La parte 1 introduce explícitamente el equilibrio térmico al terminar.'),
             evidence('wuKpEqa1_dg', '00:00', '02:00', 'La parte 3 comienza con la unidad de masa atómica y llega al número de moles.'),
             evidence('5ACMDGu_b7k', '03:00', '12:00', 'La clase 21 repasa la dilatación lineal y pV = nRT como contenidos anteriores; esto no prueba su ubicación exacta en la parte ausente.'),
         ],
         text='''ALCANCE
Este texto enlaza el final de la parte 1 con el inicio de la parte 3. La selección se apoya también en el repaso de la clase siguiente. El desarrollo matemático y la redacción son editoriales; no reproducen palabras ni tiempos del video ausente.

1. EQUILIBRIO TÉRMICO Y LEY CERO
Si dos cuerpos pueden intercambiar energía térmica, una diferencia de temperatura favorece un intercambio neto. En equilibrio térmico sus temperaturas coinciden y no hay transferencia neta de calor entre ellos. Igual temperatura no significa igual energía interna: esta también depende de la cantidad y naturaleza de la materia.

La ley cero establece que, si A y B están por separado en equilibrio térmico con C, A y B están en equilibrio térmico entre sí. Es la base del uso de un termómetro: su lectura, una vez alcanzado el equilibrio y si la medición altera poco el cuerpo, permite asignar una temperatura. Es un principio experimental; no se deduce de una ecuación anterior.

2. DILATACIÓN LINEAL
Al variar la temperatura, muchas dimensiones materiales cambian. Para un material y unas condiciones mecánicas determinados se define localmente alpha = (1/L)(dL/dT). Si alpha puede considerarse constante, integrar da L = L_0 exp(alpha Delta T). Para |alpha Delta T| mucho menor que 1, exp(x) ≈ 1 + x, y resulta:

  Delta L ≈ alpha L_0 Delta T.
  L ≈ L_0(1 + alpha Delta T).

Alpha tiene unidades K^(-1); para diferencias de temperatura se puede usar el mismo valor numérico de Delta T en K o en °C. El coeficiente depende del material y del intervalo térmico. La aproximación no describe de forma universal cambios de fase ni materiales con comportamiento anómalo.

Como extensión editorial, en un sólido isotrópico que se dilata libremente las tres longitudes se multiplican por 1 + alpha Delta T. Por ello V/V_0 ≈ (1 + alpha Delta T)^3 ≈ 1 + 3 alpha Delta T, despreciando potencias de segundo y tercer orden. Así beta ≈ 3 alpha. Esta extensión no está confirmada como contenido del tramo perdido.

3. DEL ESTADO MACROSCÓPICO A LAS PARTÍCULAS
Un gas en equilibrio puede describirse mediante presión absoluta p, volumen V, temperatura absoluta T y cantidad de sustancia n. El modelo de gas ideal relaciona estas variables:

  pV = nRT.

Para una cantidad fija, las regularidades experimentales pV = constante a T fija y V/T = constante a p fija motivan pV/T = constante. La proporcionalidad con n conduce a nR. Esto organiza leyes experimentales dentro de un modelo; no demuestra que todo gas real sea ideal. El modelo suele ser más adecuado a baja densidad y lejos de la condensación.

La conexión con la parte 3 requiere distinguir masa de una partícula, masa molar y número de partículas. La unidad de masa atómica u es un doceavo de la masa de un átomo libre de carbono-12 en reposo y en su estado fundamental; aproximadamente 1,66 × 10^(-27) kg. No es exactamente la masa del protón. Para masa total m y masa molar M:

  n = m/M; N = n N_A; pV = N k_B T; R = N_A k_B.

N cuenta partículas y n se mide en mol. Si M está en kg/mol, m debe estar en kg. En la ecuación del gas se usa T en K; no se sustituye directamente la lectura Celsius.

LO QUE NO PUEDE RESTITUIRSE
No conocemos el orden exacto, los ejemplos numéricos ni los dibujos de esta parte. Estos apartados proporcionan una continuidad conceptual utilizable, sin afirmar que agoten los treinta minutos del video.'''),
    dict(class_number=21, part=2, missing_video_id='Pom4WCH4LGs',
         status=STATUS,
         title='Trabajo del gas y enlace con la presión molecular',
         confidence='Alta para el enlace entre trabajo isotérmico y presión molecular; menor para incluir un desarrollo isobárico en esta parte concreta.',
         evidence=[
             evidence('5ACMDGu_b7k', '24:13', '30:03', 'La parte 1 plantea trabajo en una expansión isotérmica con pistón y fuente térmica.'),
             evidence('aunTeAHOekg', '00:17', '02:27', 'La parte 3 retoma la presión del modelo molecular y la compara con pV = nRT.'),
             evidence('Jifip8xcG88', '04:00', '14:00', 'La clase 20 ya desarrolla el trabajo isotérmico: respalda el método, no el contenido literal del video ausente.'),
         ],
         text='''ALCANCE
El inicio y el final del hueco están delimitados por las partes conservadas: trabajo de expansión y modelo cinético. Las deducciones siguientes construyen ese enlace. No se recuperan las intervenciones, ejercicios ni el orden exacto del profesor.

1. TRABAJO DE FRONTERA
Adoptamos W > 0 para trabajo realizado por el gas. Un pistón de área A se desplaza dx: dV = A dx. Contra una presión exterior resistente p_ext, la fuerza es p_ext A y el trabajo es delta W = p_ext A dx = p_ext dV. Si la evolución es cuasiestática y hay equilibrio mecánico en el límite, se puede usar la presión p del gas:

  W = integral de V_i a V_f de p dV.

La integral es el área con signo bajo la trayectoria p–V. Expandirse produce trabajo positivo; comprimirse, negativo. Los estados inicial y final no bastan para determinar W: hace falta la trayectoria. En expansión libre contra vacío p_ext = 0 y W = 0, aunque el volumen aumente.

2. EXPANSIÓN ISOTÉRMICA DE UN GAS IDEAL
Con n y T constantes, p = nRT/V. Sustituir en la integral anterior permite sacar nRT fuera de ella:

  W = nRT integral de V_i a V_f de dV/V
    = nRT ln(V_f/V_i).

El cociente dentro del logaritmo es adimensional. La expresión requiere las condiciones mecánicas anteriores. Como la energía interna del gas ideal depende solo de T, Delta U = 0. Usando Delta U = Q - W se obtiene Q = W: durante la expansión isotérmica entra el calor que compensa el trabajo realizado. Esta última conexión con la primera ley es una aclaración editorial; no demuestra que se formulara aquí con esta notación.

3. COMPARACIÓN CON PRESIÓN CONSTANTE
Como complemento didáctico, si p es constante y puede usarse como presión de frontera:

  W = p(V_f - V_i) = nR(T_f - T_i).

La segunda igualdad usa el gas ideal con n fijo. En el gráfico p–V el área es un rectángulo. No se aplica la fórmula logarítmica de la isoterma, porque la temperatura ahora puede variar. El tema es compatible con la descripción general de la clase, pero los extremos conservados no prueban que esta deducción estuviera en la parte 2.

4. DE LOS CHOQUES A LA PRESIÓN
Se consideran N moléculas de masa m_0 en una caja cúbica de lado L: volumen molecular despreciable, choques elásticos y movimiento sin dirección privilegiada. Una molécula con componente v_x entrega a una pared un impulso de módulo 2m_0|v_x|. Entre dos impactos con esa misma pared transcurre 2L/|v_x|. Dividir impulso entre tiempo da una fuerza media m_0 v_x²/L. Al sumar las moléculas y dividir entre el área L²:

  p = (m_0/V) suma(v_x²) = (N m_0/V)<v_x²>.

Por isotropía, las medias de v_x², v_y² y v_z² son iguales. Como v² = v_x² + v_y² + v_z², cada media vale <v²>/3. Con rho = N m_0/V:

  p = (N m_0/3V)<v²> = (rho/3)<v²>.

Esta es la expresión que retoma la parte 3. Compararla con pV = N k_B T conduce a (1/2)m_0<v²> = (3/2)k_B T, desarrollada en la continuación. Se trata de energía cinética media traslacional: no equivale necesariamente a toda la energía interna de una molécula.

LO QUE NO PUEDE RESTITUIRSE
No conocemos los datos ni las soluciones de eventuales ejercicios intermedios. Estas demostraciones estándar enlazan los contenidos observados, sin asignarles tiempos dentro de la parte ausente.'''),
    dict(class_number=25, part=2, missing_video_id='611euyOB_NU',
         status=STATUS,
         title='Cierre del balance por caminos y ciclo térmico hipotético',
         confidence='Alta para completar el balance previo; parcial para el siguiente ejercicio. El ciclo propuesto es una hipótesis compatible, no un enunciado recuperado.',
         evidence=[
             evidence('V_hCFD-yr0M', '24:00', '30:01', 'La parte 1 termina calculando entropía y trabajo del camino con un tramo isobárico.'),
             evidence('nf6yO4iNQiM', '00:00', '01:20', 'La parte 3 menciona C→A a volumen constante y T_C = T_B.'),
             evidence('nf6yO4iNQiM', '01:20', '02:23', 'Se menciona un enlace adiabático hacia B, una expresión reconocida como T_A por 2 elevado a gamma menos 1 y el calor de cada evolución.'),
         ],
         text='''ALCANCE
Hay dos tareas distintas: cerrar el problema de caminos iniciado en la parte 1 y explicar un posible ciclo compatible con la continuación de la parte 3. La segunda es más incierta. La igualdad T_C = T_B por sí sola NO demuestra que todo el recorrido B→C fuera isotérmico.

1. CIERRE DEL PROBLEMA ANTERIOR
En el problema conservado, el camino B comprime isotérmicamente de V_0 a V_0/2, a T_0, y luego expande a presión 2p_0 hasta 2V_0. Por tanto:

  W_B = -nRT_0 ln 2 + 2p_0(2V_0 - V_0/2)
      = nRT_0(3 - ln 2).
  Delta U_B = 3n C_V,m T_0.
  Q_B = Delta U_B + W_B.
  Delta S_B = -nR ln 2 + n C_p,m ln 4.

Aquí p_0 V_0 = nRT_0 y T_f = 4T_0. Con C_p,m = C_V,m + R, el cambio de entropía coincide con el del otro camino. Para el gas monoatómico del enunciado previo, C_V,m = 3R/2; no se traslada esa suposición automáticamente al ejercicio siguiente. Este cierre se deduce del problema disponible, aunque no sabemos cómo lo explicó el profesor en la parte ausente.

2. LO QUE SUGIERE LA CONTINUACIÓN
La parte 3 permite conservar Q_CA = n C_V,m(T_A - T_C) para un tramo a volumen constante, con capacidad molar constante. También menciona T_C = T_B y un enlace adiabático que permite calcular T_B. La lectura automática de T_B parece corresponder a T_A 2^(gamma - 1); sin pizarra no se garantiza el factor ni la escritura exacta.

3. EJEMPLO EDITORIAL CON HIPÓTESIS EXPLÍCITAS
Para desarrollar una solución coherente suponemos un gas ideal con n fijo, capacidades molares constantes y gamma = C_p,m/C_V,m > 1. Proponemos estos tramos:

  A→B: compresión adiabática reversible desde V_A hasta V_B = V_A/r, r > 1.
  B→C: expansión isotérmica a T_B hasta V_C = V_A (hipótesis añadida).
  C→A: enfriamiento isócoro que cierra el ciclo.

Estos son los datos de nuestro ejemplo, no datos recuperados del video. Si la lectura del factor 2 es correcta y el enlace es adiabático reversible, se toma r = 2. No se asignan números de moles, temperaturas, presiones ni un tipo de gas que el fragmento no confirma.

4. ESTADOS Y BALANCES DEL EJEMPLO
En la adiabática reversible, delta Q = 0 y n C_V,m dT = -p dV = -nRT dV/V. Integrando resulta T V^(gamma - 1) = constante. Si theta = r^(gamma - 1):

  T_B = T_C = theta T_A; p_B = p_A r^gamma; p_C = theta p_A.

Con Q positivo hacia el gas y W positivo realizado por él:

  A→B: Q_AB = 0; W_AB = n C_V,m(T_A - T_B) < 0;
       Delta U_AB = n C_V,m(T_B - T_A).
  B→C: Delta U_BC = 0; Q_BC = W_BC = nRT_B ln r > 0.
  C→A: W_CA = 0; Q_CA = Delta U_CA = n C_V,m(T_A - T_B) < 0.

El gas recibe trabajo en la compresión, absorbe calor y realiza trabajo en la expansión isotérmica, y cede calor al enfriarse a volumen constante. Que un cálculo use delta Q no significa que el calor siempre entre: su signo determina la dirección.

Al sumar los tres tramos, Delta U_ciclo = 0 y:

  W_ciclo = Q_neto = nRT_B ln r - n C_V,m(T_B - T_A).
  eta = W_ciclo/Q_BC
      = 1 - (1 - 1/theta)/[(gamma - 1) ln r].

Para r > 1 este ejemplo entrega trabajo neto positivo. Como comprobación por estados, Delta S_AB = 0, Delta S_BC = nR ln r y Delta S_CA = n C_V,m ln(T_A/T_B) = -nR ln r: la suma es cero. Esto comprueba el regreso del gas al estado inicial; no establece que el intercambio con un entorno cualquiera sea reversible.

LO QUE PERMANECE DESCONOCIDO
Faltan el enunciado, el diagrama y los datos reales del segundo problema. La hipótesis de B→C isotérmico es esencial para sus valores de Q y W. El ejemplo se puede usar como material editorial, rotulado como tal; no como solución confirmada del ejercicio original.'''),
]


def render(item):
    refs = []
    for ref in item['evidence']:
        refs.append(f"- {ref['video_id']} ({ref['start']}–{ref['end']}): {ref['observation']}\n"
                    f"  https://www.youtube.com/watch?v={ref['video_id']}")
    return '\n'.join([
        LABEL, f"CLASE {item['class_number']} — PARTE {item['part']}", item['title'],
        f"Video sin subtítulos: https://www.youtube.com/watch?v={item['missing_video_id']}",
        '', 'CONFIANZA: ' + item['confidence'], '', 'EVIDENCIA DISPONIBLE', *refs,
        '', 'Los tiempos anteriores pertenecen a videos disponibles, no al tramo ausente.',
        '', item['text'].strip(), '',
    ])
