"""Figuras de los ejemplos de clase, con geometría y curvas reproducibles."""
from html import escape
from pathlib import Path
import math
from diagrams import text, line, arrow, rect, circle, INK, RED, BLUE, PALE

FIGURES = {}


def add(key, body, caption):
    FIGURES[key] = (body, caption)


def curve(points, color=RED):
    return '<path d="M' + ' L'.join(f'{x:.2f} {y:.2f}' for x,y in points) + f'" fill="none" stroke="{color}" stroke-width="3"/>'


add('atmosfera', arrow(70,215,550,215)+arrow(70,215,70,35)+text(550,245,'z')+text(40,35,'p/p₀',17)
    +curve([(70+450*i/60,215-160*math.exp(-3*i/60)) for i in range(61)])
    +text(45,60,'1',17)+text(330,70,'ρ / ρ₀ = p / p₀')+text(330,105,'Modelo isotermo, g constante',18),
    'La presión disminuye exponencialmente con la altura solo bajo el modelo ρ/ρ₀ = p/p₀ y gravedad constante. El eje horizontal representa altura, no profundidad.')

add('iceberg',rect(70,90,460,125)+rect(220,76,160,130,'#f1f1f1')+line(70,90,530,90,BLUE)
    +text(300,45,'Hielo en agua de mar')+text(440,150,'89,3 %',22)+text(440,177,'sumergido',17)
    +text(105,65,'10,7 %',19,'start')+line(170,68,220,82)+text(300,248,'Porcentaje del volumen total, no de cualquier altura',17),
    'Con ρ_hielo = 0,92 y ρ_mar = 1,03 g/cm³, queda sumergido el 89,3 % del volumen. El bloque regular es esquemático; un iceberg irregular no tiene esa misma fracción de altura.')

add('bloque-dos-liquidos',rect(45,90,220,120)+rect(335,90,220,120,'#eadcb9')
    +rect(105,50,100,120,'#e5d7c8')+rect(395,78,100,120,'#e5d7c8')
    +line(45,90,265,90,BLUE)+line(335,90,555,90,BLUE)
    +text(155,32,'Agua: 2/3 sumergido',18)+text(445,32,'Aceite: 0,90 sumergido',18)
    +text(300,246,'Mismo bloque y mismo peso; cambia el empuje por volumen',17),
    'El mismo bloque necesita sumergir más volumen en el aceite para equilibrar su peso. Las alturas dibujadas corresponden a un bloque de sección constante.')

add('varilla',rect(55,110,225,110)+rect(110,55,60,130,'#e5d7c8')
    +rect(320,110,225,110)+rect(375,80,60,130,'#e5d7c8')
    +line(55,110,280,110,BLUE)+line(320,110,545,110,BLUE)
    +line(360,55,450,55,INK,True)+arrow(460,55,460,80)+text(485,75,'x',18)
    +arrow(405,170,405,115,RED)+text(140,30,'Equilibrio',19)+text(430,30,'Hundida una distancia x',18)
    +text(300,250,'Fuerza adicional restauradora: −ρf g A x',19),
    'Al hundir la varilla una distancia x hacia abajo, aumenta el volumen sumergido en Ax. El aumento del empuje produce una fuerza hacia arriba; el modelo supone oscilación vertical de sección constante.')

add('hielo-moneda',rect(50,95,220,120)+rect(115,70,90,90,'#f0f0f0')+rect(140,60,40,10,'#a08b54')
    +line(50,95,270,95,BLUE)+arrow(285,140,320,140)
    +rect(335,115,220,100)+rect(420,199,40,12,'#a08b54')+line(335,95,555,95,INK,True)
    +text(160,35,'Antes: moneda sobre hielo',17)+text(445,35,'Después: moneda hundida',17)
    +text(300,250,'La moneda desplaza menos volumen al hundirse',18),
    'Variante resuelta editorialmente: si la moneda se hunde, pasa de contribuir m/ρ_agua al desplazamiento a ocupar m/ρ_moneda. El nivel baja. El hielo solo, flotando en agua, no cambia el nivel al fundirse en este modelo.')

add('termometro-gas',rect(65,105,180,100)+rect(245,155,70,12)+rect(305,85,12,82)
    +'<circle cx="311" cy="65" r="32" fill="white" stroke="#242424" stroke-width="2.5"/>'+arrow(311,65,330,48,RED)
    +text(155,145,'Gas a volumen',18)+text(155,175,'constante',18)
    +text(445,115,'Se mide p',20)+text(445,150,'y se calibra T',20)
    +text(300,245,'Gas diluido: T ≈ 273,16 K × p / ptriple',19),
    'El termómetro de gas relaciona presión y temperatura a volumen fijo. El punto triple es la referencia histórica descrita por la clase; no es la definición actual del kelvin.')

add('dilatacion',rect(80,65,340,30,'#c7c8c9')+rect(80,150,400,30,'#e0b8b9')
    +line(420,55,420,205,INK,True)+arrow(420,200,480,200)
    +text(250,48,'L₀ a temperatura inicial',19)+text(280,135,'L ≈ L₀ (1 + α ΔT)',20)
    +text(450,233,'ΔL',20)+text(180,233,'Dilatación libre',18),
    'La variación de longitud es aproximadamente α L₀ ΔT para cambios pequeños y coeficiente constante. El aumento de longitud está exagerado para mostrarlo; no representa un material concreto.')

# Dos recorridos con los mismos extremos; ejes normalizados exactos.
X=lambda v:80+190*v
Y=lambda p:225-80*p
axes=arrow(70,235,545,235)+arrow(70,235,70,30)+text(542,260,'V/V₀',17)+text(40,28,'p/p₀',17)
route_a=curve([(X(v),Y(1/v)) for v in [1+i/60 for i in range(61)]],BLUE)+line(X(2),Y(.5),X(2),Y(2),BLUE)
route_b=curve([(X(v),Y(1/v)) for v in [1-i/120 for i in range(61)]],RED)+line(X(.5),Y(2),X(2),Y(2),RED)
add('caminos-clase25',axes+route_a+route_b+circle(X(1),Y(1),5,INK)+circle(X(2),Y(2),5,INK)
    +text(X(1)-15,Y(1)-15,'I',18)+text(X(2)+15,Y(2)-12,'F',18)
    +arrow(X(1.3),Y(1/1.3),X(1.5),Y(1/1.5),BLUE)+arrow(X(1),Y(2),X(1.3),Y(2),RED)
    +text(325,35,'B: compresión + isóbara',17,color=RED)+text(300,218,'A: expansión + isócora',17,color=BLUE)
    +text(X(.5),258,'0,5',15)+text(X(1),258,'1',15)+text(X(2),258,'2',15)
    +text(50,Y(.5)+5,'0,5',15)+text(50,Y(1)+5,'1',15)+text(50,Y(2)+5,'2',15),
    'Clase 25: ambos caminos van de (p₀,V₀) a (2p₀,2V₀). A expande isotérmicamente y calienta a volumen fijo; B comprime isotérmicamente y expande a presión fija. Las curvas se calculan con pV = nRT.')

# Solo un ejemplo del ciclo inferido: r=2 y gamma=5/3 para dibujar.
theta=2**(2/3)
xx=lambda v:70+420*v
yy=lambda p:235-60*p
add('ciclo-inferido',arrow(65,235,550,235)+arrow(65,235,65,25)+text(545,260,'V/Vₐ',17)+text(35,25,'p/pₐ',17)
    +curve([(xx(v),yy(v**(-5/3))) for v in [1-i/120 for i in range(61)]],BLUE)
    +curve([(xx(v),yy(theta/v)) for v in [.5+i/120 for i in range(61)]],RED)
    +line(xx(1),yy(theta),xx(1),yy(1),INK)
    +arrow(xx(.95),yy(.95**(-5/3)),xx(.85),yy(.85**(-5/3)),BLUE)
    +arrow(xx(.7),yy(theta/.7),xx(.8),yy(theta/.8),RED)
    +arrow(xx(1),yy(theta),xx(1),yy(1),INK)
    +text(xx(1)+20,yy(1)+9,'A',20)+text(xx(.5)-20,yy(theta/.5),'B',20)+text(xx(1)+20,yy(theta),'C',20)
    +text(390,28,'Ejemplo inferido',19)+text(190,215,'r = 2; γ = 5/3',17),
    'Ciclo hipotético, no diagrama recuperado: A→B adiabática reversible, B→C isoterma supuesta y C→A isócora. Para dibujar se eligen r = 2 y γ = 5/3; el texto conserva parámetros generales y no atribuye ese gas al profesor.')

add('dos-camaras',rect(80,65,440,140,'white')+rect(82,67,275,136,'#ead0d5')+rect(370,67,148,136,PALE)
    +rect(357,65,13,140,'#8c8c8c')+arrow(20,135,78,135,RED)+text(45,105,'Q',20)
    +text(215,110,'A se expande',20)+text(215,150,'recibe calor',18)
    +text(444,110,'B se comprime',17)+text(444,150,'Q(B) = 0',20)
    +arrow(340,225,390,225,INK)+text(300,35,'Pistón adiabático móvil',20)
    +text(300,260,'Caja rígida: V(A) + V(B) = 2V₀',20),
    'Se calienta A y el pistón adiabático comprime B. El volumen exterior permanece fijo. La distribución de tamaños es esquemática; las expresiones de estado se calculan en función de γ.')


def write():
    folder=Path(__file__).resolve().parents[1]/'dist/assets/clases'
    folder.mkdir(parents=True,exist_ok=True)
    for key,(body,caption) in FIGURES.items():
        (folder/f'{key}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" role="img" aria-labelledby="title"><title id="title">{escape(caption)}</title><rect width="600" height="270" fill="white"/><g font-family="Arial,sans-serif">{body}</g></svg>')
