"""Pasos de deducción originales. Las leyes empíricas se identifican como puntos de partida."""
D={}
def add(key,basis,*steps):D[key]={'basis':basis,'steps':[{'text':t,'latex':e} for t,e in steps]}
add('fluidos-y-densidad','La densidad es una definición: masa por volumen. El peso procede de la fuerza gravitatoria local, no de la definición de densidad.',
('Divide el cuerpo en porciones de volumen pequeño. La masa de cada porción es su densidad por su volumen.',r'\Delta m_j\simeq\rho_j\Delta V_j'),
('Suma las masas y toma el límite continuo. Si la densidad es uniforme, puede salir de la integral.',r'm=\int_V\rho\,\mathrm dV\quad\xrightarrow{\rho\ \text{constante}}\quad m=\rho V'),
('Divide por el volumen para obtener la densidad media. Después calcula el peso usando la gravedad local.',r'\bar\rho=\frac mV,\qquad P=mg'))
add('presion-y-equilibrio-hidrostatico','Partimos del equilibrio de fuerzas y de la definición de presión. El eje z apunta hacia arriba; g es la magnitud positiva de la gravedad.',
('Sobre una lámina de área A y espesor dz actúan dos fuerzas de presión y su peso. La presión de arriba es p + dp.',r'pA-(p+\mathrm dp)A-\rho gA\,\mathrm dz=0'),
('Cancela pA, divide por A dz e integra entre dos alturas.',r'\frac{\mathrm dp}{\mathrm dz}=-\rho g,\qquad p_2-p_1=-\int_{z_1}^{z_2}\rho g\,\mathrm dz'),
('Si densidad y gravedad son constantes y el punto está h por debajo de la referencia, z₂ − z₁ = −h.',r'p-p_0=-\rho g(-h)=\rho gh'),
('Una cara recibe fuerzas desde ambos lados. Solo con presión neta uniforme se reduce la integral a un producto.',r'F_{\mathrm{neta}}=\int_A(p_{\mathrm{int}}-p_{\mathrm{ext}})\,\mathrm dA=(p_{\mathrm{int}}-p_{\mathrm{ext}})A'))
add('manometros','Usamos la ecuación hidrostática. Despreciamos capilaridad y tomamos densidad constante dentro de cada tramo.',
('Escoge un punto a la altura de la superficie del brazo izquierdo. Al bajar desde la superficie derecha, la presión aumenta.',r'p_{\mathrm{izq}}=p_{\mathrm{atm}}+\rho g(z_{\mathrm{der}}-z_{\mathrm{izq}})'),
('En el mismo líquido conectado y a la misma altura, esa presión coincide con la aplicada por el gas.',r'p_{\mathrm{gas}}-p_{\mathrm{atm}}=\rho g(z_{\mathrm{der}}-z_{\mathrm{izq}})'),
('Con varios líquidos se suman los cambios de cada tramo. En un barómetro se cambia la presión de la referencia superior.',r'p_B-p_A=-\sum_j\rho_jg\,\Delta z_j,\qquad p_{\mathrm{atm}}=p_{\mathrm{sup}}+\rho gh'))
add('pascal-y-prensa-hidraulica','Se comparan equilibrios de un líquido incompresible. En la prensa ideal se desprecian fricción, fugas, peso de pistones y cambios de energía del líquido.',
('Resta las presiones antes y después de aplicar la carga. Si densidad y geometría no cambian, la contribución gravitatoria se cancela.',r'\Delta p=(p_{0,\mathrm{desp}}+\rho gh)-(p_{0,\mathrm{antes}}+\rho gh)=\Delta p_0'),
('A la misma altura, iguala las presiones manométricas bajo ambos pistones y despeja la fuerza de salida.',r'\frac{F_1}{A_1}=\frac{F_2}{A_2}\quad\Longrightarrow\quad F_2=F_1\frac{A_2}{A_1},\qquad A=\pi(d/2)^2'),
('Iguala los volúmenes desplazados. Multiplica la relación de fuerzas por la de recorridos para comprobar el trabajo.',r'A_1s_1=A_2s_2\quad\Longrightarrow\quad F_2s_2=F_1\frac{A_2}{A_1}\frac{A_1}{A_2}s_1=F_1s_1'),
('A distinta altura, la ecuación hidrostática corrige la relación de presiones.',r'\frac{F_2}{A_2}-\frac{F_1}{A_1}=-\rho g(z_2-z_1)'))
add('arquimedes-y-peso-aparente','Usamos el equilibrio hidrostático y el equilibrio mecánico. La demostración del bloque permite ver la diferencia de fuerzas antes de generalizar la forma.',
('Para un bloque de área horizontal A y altura h sumergida, resta las fuerzas de presión sobre sus caras.',r'E=(p_{\mathrm{inf}}-p_{\mathrm{sup}})A=\rho_fghA=\rho_fgV_{\mathrm{des}}'),
('Para cualquier forma, imagina el mismo volumen lleno de fluido. Las presiones deben sostener exactamente su peso; al sustituirlo por el objeto, la fuerza de presión no cambia.',r'E=\text{peso del fluido desplazado}'),
('El equilibrio del objeto suspendido da su tensión. Si está totalmente sumergido, combina las dos pesadas para despejar su densidad.',r'T+E-P=0,\qquad P-T=\rho_fgV,\qquad P=\rho_cgV'),
('Divide las dos expresiones para eliminar volumen y gravedad.',r'\frac{P}{P-T}=\frac{\rho_c}{\rho_f}\quad\Longrightarrow\quad\rho_c=\rho_f\frac{P}{P-T}'))
add('flotacion-y-carga','Partimos de Arquímedes y del equilibrio vertical de un cuerpo que flota libremente. Despreciamos empuje del aire y tensión superficial.',
('Iguala empuje y peso. La gravedad se cancela y queda el volumen sumergido requerido.',r'\rho_fgV_{\mathrm{sum}}=mg\quad\Longrightarrow\quad V_{\mathrm{sum}}=\frac m{\rho_f}'),
('Divide por el volumen exterior para obtener la fracción sumergida en función de la densidad media.',r'\frac{V_{\mathrm{sum}}}{V_{\mathrm{ext}}}=\frac{m/V_{\mathrm{ext}}}{\rho_f}=\frac{\rho_{\mathrm{med}}}{\rho_f}'),
('Para un prisma, escribe el volumen como área de base por calado. Impón después el bordo libre mínimo.',r't=\frac m{\rho_fA_b},\qquad t_{\max}=H-b_{\min},\qquad m_{\lim}=\rho_fA_b(H-b_{\min})'),
('Resta la masa que ya lleva. La condición angular requiere además momentos equilibrados; un término lineal restaurador tiene signo opuesto al giro.',r'\Delta m_{\max}=m_{\lim}-m_{\mathrm{actual}},\qquad\tau(\theta)\simeq-\kappa\theta\quad(\kappa>0\text{ para restauración})'))
add('calor-capacidad-equivalente','El calor específico se define para un proceso especificado. La equivalencia de caloría termoquímica y joule es una convención exacta, no una ley que deba deducirse.',
('Expresa la definición de calor específico como un pequeño aporte de calor.',r'c(T)=\frac1m\frac{\delta Q}{\mathrm dT}\quad\Longrightarrow\quad\delta Q=mc(T)\,\mathrm dT'),
('Suma todos los aportes entre las temperaturas inicial y final. Si c es constante, sale de la integral.',r'Q=m\int_{T_i}^{T_f}c(T)\,\mathrm dT=mc(T_f-T_i)=mc\Delta T'),
('La capacidad de la muestra es mc. Para un calentador exterior, suma la potencia útil a lo largo del tiempo.',r'C_{\mathrm{muestra}}=mc,\qquad Q=\int_0^\tau\eta(t)P(t)\,\mathrm dt'),
('Con potencia y eficiencia constantes, el área bajo la curva es un rectángulo.',r'Q=\eta P\tau,\qquad1\,\mathrm{cal}_{\mathrm{th}}=4{,}184\,\mathrm J'))
add('calorimetria-cambios-fase','La conservación de energía se aplica al conjunto aislado. Se suponen capacidades constantes, ausencia de trabajo externo apreciable y, en el primer despeje, ausencia de cambio de fase.',
('Escribe el calor de cada cuerpo y del calorímetro con el mismo criterio: capacidad por temperatura final menos inicial.',r'0=\sum_jm_jc_j(T_f-T_{j,i})+C_{\mathrm{cal}}(T_f-T_{\mathrm{cal},i})'),
('Agrupa todos los términos que contienen la temperatura final a un lado.',r'T_f\left(\sum_jm_jc_j+C_{\mathrm{cal}}\right)=\sum_jm_jc_jT_{j,i}+C_{\mathrm{cal}}T_{\mathrm{cal},i}'),
('Divide por la capacidad total. El resultado debe estar entre las temperaturas iniciales si todas las capacidades son positivas.',r'T_f=\frac{\sum_jm_jc_jT_{j,i}+C_{\mathrm{cal}}T_{\mathrm{cal},i}}{\sum_jm_jc_j+C_{\mathrm{cal}}}'),
('Si cambia una fase, usa la definición de calor latente e integra la masa transformada. Añade ese término al balance antes de resolver.',r'\delta Q=\pm L\,\mathrm dm_{\mathrm{tr}}\quad\Longrightarrow\quad Q=\pm L\int_0^{m_{\mathrm{tr}}}\mathrm dm=\pm m_{\mathrm{tr}}L'))
add('trabajo-pv-trayectoria','Se usa la definición mecánica de trabajo sobre un pistón. Para usar la presión uniforme del gas en toda la trayectoria, se supone equilibrio mecánico cuasiestático sin fricción.',
('Multiplica la presión por el área para obtener la fuerza y el área por el desplazamiento para obtener el cambio de volumen.',r'F=pA,\qquad\mathrm dV=A\,\mathrm dx'),
('Sustituye ambas relaciones en fuerza por desplazamiento.',r'\delta W=F\,\mathrm dx=pA\,\mathrm dx=p\,\mathrm dV'),
('Suma los trabajos elementales. Solo si la presión es constante puede salir de la integral.',r'W=\int_{V_i}^{V_f}p(V)\,\mathrm dV\quad\xrightarrow{p\ \text{constante}}\quad W=p(V_f-V_i)'),
('Para un ciclo suma los tramos manteniendo el sentido de cada uno. Las compresiones tienen volumen decreciente.',r'W_{\mathrm{ciclo}}=\sum_j\int_{V_{j,i}}^{V_{j,f}}p_j(V)\,\mathrm dV=\oint p\,\mathrm dV'))
add('primera-ley-signos','La primera ley expresa un principio experimental: la conservación de energía. Las ecuaciones siguientes son consecuencias de elegir la frontera y los signos, no una demostración independiente del principio.',
('Define Q positivo hacia dentro y W positivo hacia fuera. Si la energía macroscópica no cambia, todo el balance corresponde a energía interna.',r'\Delta U=Q-W'),
('Si otra fuente usa trabajo sobre el sistema, cambia su signo antes de comparar fórmulas.',r'W_{\mathrm{sobre}}=-W\quad\Longrightarrow\quad\Delta U=Q+W_{\mathrm{sobre}}'),
('Suma los balances de pequeños pasos. Las diferencias sucesivas de U se cancelan, salvo los estados inicial y final.',r'\sum_j(U_{j+1}-U_j)=U_f-U_i=\sum_jQ_j-\sum_jW_j'),
('Al cerrar un ciclo, U final es U inicial. El calor neto y el trabajo neto deben ser iguales.',r'\Delta U_{\mathrm{ciclo}}=0\quad\Longrightarrow\quad Q_{\mathrm{neto}}=W_{\mathrm{neto}}'))
add('procesos-termodinamicos','Usamos gas ideal de composición fija, primera ley y únicamente trabajo de volumen. Para las potencias adiabáticas, añadimos reversibilidad y capacidades molares constantes.',
('A volumen fijo no hay trabajo de expansión. A presión fija el trabajo adicional por kelvin y por mol es R.',r'\delta Q_V=nC_V\,\mathrm dT,\qquad\delta Q_p=nC_V\,\mathrm dT+p\,\mathrm dV=n(C_V+R)\,\mathrm dT'),
('Compara con la definición de Cp para obtener Mayer. En la isoterma, sustituye p = nRT/V dentro de la integral de trabajo.',r'C_p=C_V+R,\qquad W=nRT\int_{V_i}^{V_f}\frac{\mathrm dV}{V}=nRT\ln\frac{V_f}{V_i}'),
('En una adiabática reversible, δQ = 0. Separa las variables y divide por nT.',r'nC_V\,\mathrm dT=-\frac{nRT}{V}\,\mathrm dV\quad\Longrightarrow\quad\frac{\mathrm dT}{T}=-\frac R{C_V}\frac{\mathrm dV}{V}'),
('Con capacidades constantes, R/Cv = γ − 1. Integra, exponencia y sustituye la ecuación de estado.',r'\ln\frac{T_f}{T_i}=-(\gamma-1)\ln\frac{V_f}{V_i}\quad\Longrightarrow\quad TV^{\gamma-1}=\mathrm{const.},\quad pV^\gamma=\mathrm{const.}'),
('Como no entra calor, el trabajo es la disminución de energía interna.',r'W=-\Delta U=nC_V(T_i-T_f)=\frac{p_iV_i-p_fV_f}{\gamma-1}'))
add('gas-ideal-mol-avogadro','El mol y las masas por entidad son definiciones. La ecuación de gas ideal resume un modelo contrastado experimentalmente; no se deduce únicamente de contar partículas.',
('Multiplica moles por entidades por mol. La masa total puede escribirse tanto con partículas como con moles.',r'N=nN_A,\qquad m_{\mathrm{total}}=Nm=nM\quad\Longrightarrow\quad m=\frac M{N_A}'),
('Usa N = nNA y R = NAkB para pasar de la forma molecular a la molar.',r'pV=Nk_BT=nN_Ak_BT=nRT'),
('Para una cantidad fija, divide por T. La igualdad en dos estados sale de que nR no cambia.',r'\frac{pV}{T}=nR\quad\Longrightarrow\quad\frac{p_1V_1}{T_1}=\frac{p_2V_2}{T_2}'),
('Aplica la regla del producto y divide por pV = nRT. Si T es constante, el lado derecho es cero.',r'V\,\mathrm dp+p\,\mathrm dV=nR\,\mathrm dT,\qquad\frac{\mathrm dp}{p}+\frac{\mathrm dV}{V}=\frac{\mathrm dT}{T}'))
add('modelo-molecular-presion','Partimos de la mecánica de Newton, rebotes elásticos y un gas ideal isotrópico en una caja cúbica. L es su lado y m la masa de una partícula.',
('En cada choque la pared recibe 2m|vx|. En el modelo de vuelo entre paredes, el tiempo entre choques con la misma pared es 2L/|vx|.',r'F_1=\frac{2m|v_x|}{2L/|v_x|}=\frac{mv_x^2}{L}'),
('Suma las fuerzas de N partículas y divide por el área L². Usa V = L³.',r'p=\frac{1}{L^2}\sum_i\frac{mv_{x,i}^2}{L}=\frac{Nm}{V}\langle v_x^2\rangle'),
('La isotropía iguala las tres componentes cuadráticas. Su suma es el cuadrado de la rapidez.',r'\langle v^2\rangle=3\langle v_x^2\rangle\quad\Longrightarrow\quad pV=\frac{Nm}{3}\langle v^2\rangle'),
('Identifica la energía cinética de traslación total.',r'K_{\mathrm{tr}}=\frac{Nm}{2}\langle v^2\rangle\quad\Longrightarrow\quad pV=\frac23K_{\mathrm{tr}}'))
add('temperatura-rapidez-rms','Combinamos el balance de impulsos con la ecuación de estado ideal. Para la distribución se supone equilibrio clásico, sin flujo colectivo y sin efectos relativistas.',
('Iguala las dos expresiones de pV. Divide entre N y despeja el cuadrado medio de la rapidez.',r'\frac{Nm}{3}\langle v^2\rangle=Nk_BT\quad\Longrightarrow\quad\langle v^2\rangle=\frac{3k_BT}{m}'),
('Toma la raíz para obtener rms. Usa m = M/NA y R = NAkB para escribirlo con masa molar.',r'v_{\mathrm{rms}}=\sqrt{\frac{3k_BT}{m}}=\sqrt{\frac{3RT}{M}},\qquad\frac m2\langle v^2\rangle=\frac32k_BT'),
('Cada componente de velocidad tiene un factor gaussiano. Multiplica las tres densidades y agrupa los vectores cuya rapidez está entre v y v + dv: su capa esférica tiene volumen 4πv²dv.',r'F(v)=4\pi\left(\frac{m}{2\pi k_BT}\right)^{3/2}v^2e^{-av^2},\qquad a=\frac{m}{2k_BT}'),
('El máximo satisface derivada de ln F igual a cero. Para la media integra vF(v); la integral de v³ exp(−av²) es 1/(2a²).',r'\frac{\mathrm d\ln F}{\mathrm dv}=\frac2v-2av=0\quad\Longrightarrow\quad v_{\mathrm{mp}}=\frac1{\sqrt a}=\sqrt{\frac{2k_BT}{m}}'),
('Sustituye la integral en el promedio. El momento de orden dos recupera la rms ya deducida.',r'\langle v\rangle=4\pi\left(\frac a\pi\right)^{3/2}\frac1{2a^2}=\sqrt{\frac{8k_BT}{\pi m}},\qquad\langle v^2\rangle=\int_0^\infty v^2F(v)\,\mathrm dv'))
add('equiparticion-grados-libertad','Para un término E = ax² con a positivo, la estadística clásica de equilibrio asigna peso exp(−βax²), donde β = 1/(kBT).',
('Normaliza el peso gaussiano. Z es aquí solo la integral de normalización de una variable, no el factor de compresibilidad.',r'Z(\beta)=\int_{-\infty}^{\infty}e^{-\beta ax^2}\,\mathrm dx=\sqrt{\frac\pi{\beta a}}'),
('Derivar Z respecto de β introduce −ax² dentro de la integral. Divide por Z para obtener el promedio.',r'\langle E\rangle=-\frac1Z\frac{\mathrm dZ}{\mathrm d\beta}=-\frac{\mathrm d\ln Z}{\mathrm d\beta}=\frac1{2\beta}=\frac12k_BT'),
('Suma los f términos cuadráticos activos y multiplica por N partículas. La referencia de energía se elige aparte.',r'\langle\varepsilon\rangle=\frac f2k_BT,\qquad U-U_{\mathrm{ref}}=\frac f2Nk_BT=\frac f2nRT'),
('Una vibración armónica contiene dos términos cuadráticos, así que aporta dos veces kBT/2 cuando está plenamente activa.',r'\varepsilon_{\mathrm{vib}}=\frac12\mu u^2+\frac12\kappa q^2\quad\Longrightarrow\quad\langle\varepsilon_{\mathrm{vib}}\rangle=k_BT'))
add('capacidades-calorificas','Se usa gas ideal de composición fija con solo trabajo de volumen. El recuento f se toma constante para la deducción por equipartición.',
('Deriva la energía interna respecto de T y divide por n.',r'C_V=\frac1n\frac{\mathrm dU}{\mathrm dT}=\frac1n\frac{\mathrm d}{\mathrm dT}\left(\frac f2nRT\right)=\frac f2R'),
('A presión constante, la primera ley exige calor para energía interna y expansión.',r'nC_p\,\mathrm dT=nC_V\,\mathrm dT+p\,\mathrm dV=nC_V\,\mathrm dT+nR\,\mathrm dT'),
('Divide entre n dT. Después usa la masa molar para convertir capacidad por mol a capacidad por kilogramo.',r'C_p-C_V=R,\qquad c_p-c_V=\frac RM,\qquad\gamma=\frac{C_p}{C_V}=\frac{f+2}{f}'),
('Si la capacidad varía, integra. Mayer sigue siendo válida para gas ideal porque H = U + nRT.',r'\Delta U=n\int_{T_i}^{T_f}C_V(T)\,\mathrm dT,\qquad\mathrm dH=\mathrm dU+nR\,\mathrm dT'))
add('limites-y-aplicaciones','Se conservan gas ideal y composición fija, pero se permite que Cv cambie con la temperatura. La adiabática siguiente es reversible.',
('Relaciona el cambio de energía con la capacidad variable. En una adiabática reversible, sustituye el trabajo ideal.',r'\mathrm dU=nC_V(T)\,\mathrm dT=-p\,\mathrm dV=-\frac{nRT}{V}\,\mathrm dV'),
('Divide por nT e integra sin sacar Cv de la integral.',r'\int_{T_i}^{T_f}\frac{C_V(T)}T\,\mathrm dT=-R\ln\frac{V_f}{V_i}'),
('Solo si Cv es constante, la integral izquierda se reduce a Cv por un logaritmo. Exponencia y usa Mayer.',r'\ln\frac{T_f}{T_i}=-(\gamma-1)\ln\frac{V_f}{V_i}\quad\Longrightarrow\quad\frac{T_f}{T_i}=\left(\frac{V_i}{V_f}\right)^{\gamma-1}'),
('Un gas puede obedecer la ecuación de estado sin tener capacidad constante. Z mide la desviación de esa ecuación, no cuántos modos internos están activos.',r'Z=\frac{pV}{nRT},\qquad Z=1\ \text{en el modelo ideal}'))
add('direccion-y-reversibilidad','La primera ley conserva energía. La segunda ley añade una restricción experimental sobre el sentido de los procesos; la reversibilidad exige restaurar también el entorno.',
('Para dos cuerpos aislados del exterior, sin trabajo y con capacidades constantes positivas, suma los cambios de energía.',r'C_A(T_f-T_{A,i})+C_B(T_f-T_{B,i})=0'),
('Agrupa los términos de temperatura final y despeja.',r'(C_A+C_B)T_f=C_AT_{A,i}+C_BT_{B,i}\quad\Longrightarrow\quad T_f=\frac{C_AT_{A,i}+C_BT_{B,i}}{C_A+C_B}'),
('El balance energético da un candidato. Comprueba además la entropía del conjunto, calculada por caminos reversibles auxiliares.',r'\Delta S_{\mathrm{total}}=C_A\ln\frac{T_f}{T_{A,i}}+C_B\ln\frac{T_f}{T_{B,i}}\geq0'))
add('enunciados-y-maquinas','Los enunciados de Kelvin–Planck y Clausius son expresiones de la segunda ley. El rendimiento se define como trabajo útil dividido por calor recibido.',
('En un ciclo no hay cambio neto de energía interna. Con QH y QC como magnitudes positivas, el calor neto es su diferencia.',r'0=Q_H-Q_C-W_{\mathrm{sal}}\quad\Longrightarrow\quad W_{\mathrm{sal}}=Q_H-Q_C'),
('Sustituye ese trabajo en la definición de rendimiento y divide cada término por QH.',r'\eta=\frac{W_{\mathrm{sal}}}{Q_H}=\frac{Q_H-Q_C}{Q_H}=1-\frac{Q_C}{Q_H}'),
('Una conversión completa exigiría QC = 0. La segunda ley prohíbe ese único efecto para un dispositivo cíclico que toma calor de una sola fuente.',r'Q_C=0\quad\Longrightarrow\quad\eta=1\quad\text{(propuesta prohibida bajo esas condiciones)}'))
add('refrigeradores-y-bombas','Usamos conservación de energía sobre un ciclo y definimos COP como efecto útil dividido por trabajo de entrada. Todos los intercambios siguientes son magnitudes positivas.',
('El calor entregado al foco caliente reúne el retirado del frío y el trabajo recibido.',r'Q_H=Q_C+W_{\mathrm{ent}}'),
('Para refrigerar interesa QC; para calentar, QH. Divide el balance por el trabajo de entrada.',r'\mathrm{COP}_R=\frac{Q_C}{W_{\mathrm{ent}}},\qquad\mathrm{COP}_{BC}=\frac{Q_H}{W_{\mathrm{ent}}}=\frac{Q_C}{W_{\mathrm{ent}}}+1'),
('Con tasas constantes durante el mismo intervalo, el tiempo se cancela. Si cambian, usa cociente de integrales.',r'\mathrm{COP}_R=\frac{\dot Q_C\Delta t}{P_{\mathrm{ent}}\Delta t}=\frac{\dot Q_C}{P_{\mathrm{ent}}},\qquad\mathrm{COP}_{R,\mathrm{intervalo}}=\frac{\int\dot Q_C\,\mathrm dt}{\int P_{\mathrm{ent}}\,\mathrm dt}'))
add('carnot-y-limites','Para el cálculo explícito usamos un gas ideal de capacidades constantes en un ciclo reversible. El teorema de Carnot extiende el límite a cualquier sustancia mediante la segunda ley.',
('En las isotermas, ΔU = 0 y el calor es igual al trabajo. Escribe como positivas las magnitudes absorbida y cedida.',r'Q_H=nRT_H\ln\frac{V_b}{V_a},\qquad Q_C=nRT_C\ln\frac{V_c}{V_d}'),
('Las adiabáticas b→c y d→a satisfacen TV elevado a γ−1 constante. Divide sus relaciones para cancelar las temperaturas.',r'T_HV_b^{\gamma-1}=T_CV_c^{\gamma-1},\quad T_HV_a^{\gamma-1}=T_CV_d^{\gamma-1}\quad\Longrightarrow\quad\frac{V_b}{V_a}=\frac{V_c}{V_d}'),
('Los logaritmos son iguales. Al dividir los calores, desaparecen n, R y las razones de volumen.',r'\frac{Q_C}{Q_H}=\frac{T_C}{T_H}\quad\Longrightarrow\quad\eta_C=1-\frac{T_C}{T_H}'),
('Para el ciclo invertido, sustituye la misma razón en las definiciones de COP. Los dispositivos reales tienen valores inferiores.',r'\mathrm{COP}_{R,C}=\frac{Q_C}{Q_H-Q_C}=\frac{T_C}{T_H-T_C},\qquad\mathrm{COP}_{BC,C}=\frac{T_H}{T_H-T_C}'))
add('calcular-entropia','La relación dS = δQrev/T define el cambio de entropía en un camino reversible. El cambio depende de los estados, no del camino real.',
('Si la temperatura del intercambio reversible es constante, sácala de la integral. En una transición de fase, conserva el signo del calor.',r'\Delta S=\int_i^f\frac{\delta Q_{\mathrm{rev}}}{T}=\frac{Q_{\mathrm{rev}}}{T},\qquad\Delta S_{\mathrm{fase}}=\pm\frac{mL}{T_{\mathrm{tr}}}'),
('Para un cuerpo con capacidad mc constante y sin transición, sustituye el calor elemental e integra 1/T.',r'\Delta S=mc\int_{T_i}^{T_f}\frac{\mathrm dT}{T}=mc\ln\frac{T_f}{T_i}'),
('En un gas ideal, la primera ley reversible da calor igual a cambio de energía interna más trabajo. Divide por T.',r'T\,\mathrm dS=\mathrm dU+p\,\mathrm dV\quad\Longrightarrow\quad\mathrm dS=nC_V(T)\frac{\mathrm dT}{T}+nR\frac{\mathrm dV}{V}'),
('Integra cada término. Para expansión libre ideal aislada, las temperaturas de los extremos coinciden y solo queda el término de volumen.',r'\Delta S=n\int_{T_i}^{T_f}\frac{C_V(T)}T\,\mathrm dT+nR\ln\frac{V_f}{V_i},\qquad\Delta S_{\mathrm{libre}}=nR\ln\frac{V_f}{V_i}>0\quad(V_f>V_i)'))
add('balances-y-desigualdad','La segunda ley impone generación de entropía no negativa. Tb es la temperatura de la frontera por donde cruza el calor; las temperaturas de cocientes y logaritmos se expresan en kelvin.',
('Integra el balance de un sistema cerrado. Una temperatura de frontera variable debe permanecer dentro de la integral.',r'\Delta S_{\mathrm{sist}}=\int\frac{\delta Q}{T_b}+S_{\mathrm{gen}},\qquad S_{\mathrm{gen}}\geq0'),
('En un ciclo, el cambio de entropía del dispositivo es cero. Despeja el término de transferencia.',r'0=\oint\frac{\delta Q}{T_b}+S_{\mathrm{gen,ciclo}}\quad\Longrightarrow\quad\oint\frac{\delta Q}{T_b}\leq0'),
('Incluye los contactos y dos focos constantes. Para un motor, QH es recibido y QC cedido, ambos escritos como magnitudes positivas.',r'\frac{Q_H}{T_H}-\frac{Q_C}{T_C}\leq0\quad\Longrightarrow\quad\frac{Q_C}{Q_H}\geq\frac{T_C}{T_H}\quad\Longrightarrow\quad\eta\leq1-\frac{T_C}{T_H}'),
('En un volumen de control adiabático estacionario con una entrada y una salida de igual caudal, la acumulación y la transferencia térmica son nulas.',r'0=\dot m s_{\mathrm{ent}}-\dot m s_{\mathrm{sal}}+\dot S_{\mathrm{gen}}\quad\Longrightarrow\quad\dot S_{\mathrm{gen}}=\dot m(s_{\mathrm{sal}}-s_{\mathrm{ent}})\geq0'))
