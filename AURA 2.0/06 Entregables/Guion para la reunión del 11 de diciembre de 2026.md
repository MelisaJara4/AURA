# Guion para la reunión de AURA 2.0 del 11 de diciembre de 2026

*Intervención de unos cinco minutos.*

## Apertura

Buenos días. Para quienes veis AURA por primera vez, es una pequeña línea de producción que usamos para formación. Un robot y dos cintas transportadoras mueven las piezas. En distintos puntos de la línea se realizan operaciones y se comprueba que las piezas queden bien antes de clasificarlas.

Con AURA 2.0 queremos recuperar la fiabilidad de esa línea y hacer que sirva para más prácticas. Hoy os propongo empezar por un problema que ya hemos visto, los atascos, y aprovechar el rediseño para que la célula sea más fácil de adaptar y diagnosticar.

## Empezar por una estación modular

En las dos estaciones de perforado se han registrado atascos. Si una pieza llega un poco desplazada, el mecanismo choca con ella. Además, los soportes del mecanismo ceden al hacer fuerza y las guías pueden rozar. Una estación más rígida ayudaría con el segundo problema. También tenemos que comprobar cómo conseguimos que la pieza llegue siempre al mismo sitio.

Imaginad una placa rígida atornillada a la estructura de la cinta, con filas de agujeros que sirven como puntos de montaje. Cada estación llevaría su propia base y usaría esos mismos puntos. Así podríamos desmontar una estación, cambiarla de sitio o añadir un sensor sin fabricar un soporte nuevo para cada cambio. Si dejamos accesibles los cables y los tubos de aire, también será más fácil mantener y trasladar la célula.

La ventaja para el aula es sencilla. Si el docente quiere dedicar una práctica a sensores, puede preparar una configuración centrada en detectar la pieza. En otra sesión, el alumnado puede trabajar con la secuencia completa. **AURA se adapta al curso.** El programa también puede organizarse por estaciones, de forma que cada una se pueda probar por separado y su lógica se pueda reutilizar. A futuro, esto permitiría ofrecer una configuración base y ampliarla con los módulos que necesite cada cliente.

La placa y el prototipo tienen un coste inicial. Propongo probar una sola estación de perforado antes de extender el diseño. En varios ciclos seguidos comprobaríamos si el soporte se mantiene firme, si la pieza queda centrada y cuántos atascos ocurren. Si sigue llegando desplazada, probaríamos detener la cinta y confirmar su posición antes de accionar el mecanismo. Con esos resultados decidiremos si compensa repetir el diseño en las demás estaciones.

## Cotizar y probar la inspección en color

Las cámaras tienen tres tareas concretas. Deben distinguir el color de la pieza, detectar sus orificios y medir si el inserto quedó donde debía. Si la pieza está en movimiento, interesa tomar la foto siempre en el punto previsto. Eso ayuda a que la medida se pueda repetir de una pieza a otra.

Propongo pedir una cotización del conjunto Daheng con objetivo Basler que recomendamos en la comparativa. Es la opción de menor coste entre las estudiadas y, según el cálculo, cubre el área que necesitamos. La referencia es de **379 € por estación y 1.137 € para las tres**, solo para cámaras y objetivos. Antes de decidir la compra, quiero comprobar con piezas reales que la zona de inspección entra completa en la imagen y que podemos medir de forma repetible el desplazamiento del inserto.

## Preparar el histórico al programar el PLC

El PLC es el controlador que coordina lo que hace la línea. Al preparar el nuevo programa para el equipo Siemens, propongo dejar previsto que guarde un registro de cada ciclo. Así sabremos cuándo pasó la pieza, por qué estaciones pasó, qué resultado dio la inspección y si hubo alguna alarma. Un número de ciclo nos permitirá encontrar la imagen correspondiente.

Si un ciclo se interrumpe, podremos localizar en qué estación pasó y revisar lo que registró la cámara, si hay una imagen de ese ciclo. Más adelante, InduBrainAI podría consultar ese histórico para ayudarnos a detectar fallos que se repiten.

## Cierre

Me gustaría que hoy salgamos con tres acuerdos. El primero es dar luz verde al prototipo de una estación modular. El segundo es pedir la cotización de las cámaras y definir la prueba con piezas reales. El tercero es incluir el registro de ciclos, resultados y alarmas en el diseño del programa del PLC. Así podremos decidir con pruebas qué mejoras extender al resto de la línea y dejar preparados los datos para la siguiente fase.

## Referencias para la reunión

- [Nota de partida del 7 de diciembre](../03%20Bit%C3%A1cora/2026-12-07.md)
- [Diagnóstico de la celda, incidencias D-02 y D-05](../00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md)
- [Comparativa de cámaras y objetivos](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Comparativa%20de%20c%C3%A1maras%20para%20AURA%202.0.md)
- [Alcance y fases del proyecto AURA](../../Proyecto%20Aura.md)
