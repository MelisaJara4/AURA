---
uso: orientativo interno
tags:
  - informes
  - aura
---

# Informe inicial del proyecto AURA 2.0

*Diagnóstico preliminar y plan de recuperación y modernización de la célula didáctica de SICMA21*

| Campo             | Dato                       |
| ----------------- | -------------------------- |
| Tipo de documento | Informe técnico preliminar |
| Versión           | 0.2 (borrador)             |
| Fecha             | 30 de noviembre de 2026    |
| Autor             | M Jaramillo                |
| Clasificación     | Interno                    |
| Organización      | SICMA21                    |

## Control de documento

*Tabla 1. Historial de versiones*

| Versión | Fecha | Autor | Descripción del cambio |
| --- | --- | --- | --- |
| 0.1 | 24 de noviembre de 2026 | M Jaramillo | Borrador inicial del alcance y del plan de trabajo. |
| 0.2 | 30 de noviembre de 2026 | M Jaramillo | Ampliación del inventario y del diagnóstico, incorporación de fotografías, metas y Gantt orientativo. |

## Índice

- [[#Control de documento]]
- [[#Resumen ejecutivo]]
- [[#Introducción y objetivo]]
  - [[#Objetivo principal y metas]]
- [[#Alcance y supuestos]]
- [[#Descripción y desarrollo]]
  - [[#Qué hay instalado y qué documentación existe]]
  - [[#Fallas actuales y soluciones propuestas]]
  - [[#Evidencia fotográfica]]
  - [[#Qué haré yo]]
  - [[#Plan de proyecto y Gantt orientativo]]

## Resumen ejecutivo

AURA 2.0 recuperará y modernizará la célula didáctica de SICMA21, formada por un robot FANUC M-6iB, dos bandas transportadoras y estaciones que manipulan, inspeccionan y clasifican piezas. El diagnóstico del 30 de noviembre registra siete incidencias. Destacan la deformación de los soportes de cámaras y cilindros, el giro incompleto de la pieza, la expulsión ocasional durante el empuje y los atascos en ambas estaciones de perforado. También se detectaron cables demasiado cortos hacia el panel y un soporte del sensor de color fracturado. La valoración inicial del robot y de las bandas es favorable y su funcionamiento actual queda pendiente de comprobación. [Informe inicial de la celda](../00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md)

La propuesta es medir y corregir primero las estaciones y verificar el funcionamiento de la célula, preparar en paralelo la migración de OMRON a Siemens y la visión en color, e integrar después las funciones acordadas con InduBrainAI. El Gantt plantea doce semanas relativas al arranque y tres hitos de verificación. La fecha de inicio, las compras y la disponibilidad de la célula condicionan el calendario. [Proyecto Aura](../../Proyecto%20Aura.md)

## Introducción y objetivo

El TFG de Andrés Mauricio Villegas Zapata integró los niveles de campo, control y supervisión de la célula para reproducir un proceso industrial a escala didáctica. Su resumen documenta pruebas de entradas y salidas, secuencia y comunicaciones, y recoge como pendiente la programación completa de las cámaras. AURA 2.0 toma ese diseño como referencia. La puesta a punto se basará en el estado físico y las pruebas actuales. [Resumen del Proyecto V1.0](../../AURA%201.0/Resumen%20del%20Proyecto%20V1.0.md) · [Índice de AURA 1.0](../../AURA%201.0/Index.md)

### Objetivo principal y metas

**Recuperar el funcionamiento de la célula didáctica de SICMA21 y modernizar su control e inspección para ejecutar de forma repetible el ciclo de traslado, inspección y clasificación de piezas, con una integración comprobada con InduBrainAI.**

*Tabla 2. Metas y criterios propuestos de comprobación*

| Meta | Evidencia esperada |
| --- | --- |
| Recuperar el funcionamiento mecánico y del transporte. | Robot, dos bandas y estaciones comprobados. Giro de 90° dentro de la tolerancia acordada, empuje con la pieza guiada y perforado sin atascos en la serie de prueba acordada. |
| Actualizar el control y el montaje eléctrico. | PLC Siemens en servicio, listado de entradas y salidas actualizado, comprobación de las señales y comunicaciones afectadas y registro del recableado. |
| Actualizar la inspección y la salida de piezas. | Cámaras en color probadas con piezas representativas, sensor de color con detección repetible, caja de recogida operativa y mejoras de acabado revisadas. |
| Integrar la célula con InduBrainAI. | Funciones y datos acordados, conexión configurada y prueba documentada del intercambio previsto. |
| Dejar documentación para uso didáctico y mantenimiento. | Inventario y planos mecánicos corregidos, vistas explosionadas de los conjuntos intervenidos, registros de prueba y documentación de operación y mantenimiento. |

**Por completar:** acordar la tolerancia del giro, la cantidad de ciclos, las piezas de prueba y los criterios de aceptación de visión antes de ejecutar la validación. [Tareas de la fase 1](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md)

## Alcance y supuestos

AURA 2.0 es la segunda etapa del proyecto de la célula. Comprende tres fases de trabajo (puesta a punto, actualización de la célula e integración con InduBrainAI). La fase 2 de ese plan comprende la migración a Siemens, la visión en color, la caja de recogida y las mejoras de acabado. La plataforma modular lateral y la parada de banda por detección se evaluarán durante la puesta a punto y se incorporarán al diseño si las pruebas confirman su utilidad. [[Proyecto Aura#Alcance por fases|Fases de AURA 2.0]]

El CAD y la lista de materiales existentes guían la revisión. Las medidas y variantes se contrastarán en la célula antes de fabricar piezas, en especial las dos tolvas de perforado. El calendario supone acceso a la célula y disponibilidad de componentes a tiempo para las ventanas de montaje y prueba. Quedan por confirmar el modelo de PLC Siemens, la selección de cámaras y las funciones y datos de InduBrainAI. [Bitácora del 27 de noviembre](../03%20Bit%C3%A1cora/2026-11-27.md) · [Inventario CAD](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md)

## Descripción y desarrollo

### Qué hay instalado y qué documentación existe

*Tabla 3. Estado de partida de la célula y fuentes disponibles*

| Conjunto | Resumen y situación al inicio |
| --- | --- |
| Robot y transporte | Robot FANUC M-6iB y dos bandas. La documentación del proyecto original describe sus funciones de manipulación y transporte. Está pendiente la prueba funcional del robot y de cada banda. |
| Estaciones mecánicas | Tolvas, conjuntos de perforado, giro y empuje, estaciones de detección y alineación, estampado y mesa de salida. El inventario CAD sitúa el perforado en las estaciones 1 y 3, y el giro en la estación 2. La correspondencia con las piezas montadas se comprobará in situ. |
| Instalación eléctrica y automatización | Armario eléctrico y PLC OMRON. AURA 1.0 documenta DeviceNet con el robot y supervisión en Ignition mediante KepServerEX y OPC UA. El levantamiento actual deberá confirmar las interfaces vigentes antes de seleccionar la estrategia de migración. |
| Sensores y visión | Sensores de posición y color y cámaras de inspección. El diagnóstico registra deterioro en las fijaciones. El TFG deja la programación de cámaras como pendiente histórico. |
| Documentación y CAD | Se dispone del TFG, los planos históricos y el paquete Pack and Go de AURA 2.0. El inventario del paquete identifica 129 partidas de la BOM y 109 archivos CAD. La bitácora recoge piezas adicionales por identificar y diferencias entre las dos tolvas. |

Fuentes · [Diagnóstico de la célula](../00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md) · [Documentación del FANUC M-6iB](../02%20Investigaci%C3%B3n/FANUC%20M-6iB/Documentaci%C3%B3n%20del%20FANUC%20M-6iB.md) · [Resumen del Proyecto V1.0](../../AURA%201.0/Resumen%20del%20Proyecto%20V1.0.md) · [Inventario CAD](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md) · [Bitácora del 27 de noviembre](../03%20Bit%C3%A1cora/2026-11-27.md)

### Fallas actuales y soluciones propuestas

*Tabla 4. Incidencias que orientan la puesta a punto*

| Incidencia | Falla registrada | Solución candidata y siguiente paso |
| --- | --- | --- |
| D-01 · Soportes de cámaras | Flexión de tres soportes impresos, dos horizontales y uno vertical. | Comparar un diseño impreso reforzado con uno metálico. Comprobar la rigidez y la alineación con la cámara instalada antes de fabricar el juego. |
| D-02 · Soportes de cilindros | Los soportes metálicos ceden y rozan las guías de las tolvas. | Medir cada montaje y sustituir o reforzar la geometría en S. Comprobar el recorrido libre en ambas estaciones. |
| D-03 · Giro de pieza | La pieza no alcanza los 90° previstos. Se atribuye a la fricción con el recubrimiento de la banda. | Comparar una pinza mecánica automática con una garra de miniservo. Probar la alternativa elegida y medir la orientación de salida. |
| D-04 · Empuje | El cilindro desplaza la pieza bruscamente y puede expulsarla de la trayectoria. | Revisar la velocidad de avance, el contacto con la pieza y la necesidad de una guía o retención. Verificar el traslado con piezas representativas. |
| D-05 · Perforado | El descentrado en ambas estaciones impide alinear los elementos de inserción con los orificios y provoca atascos. | Medir y ajustar guías y topes de cada estación. Probar la parada y la confirmación de posición antes de accionar el cilindro. |
| D-06 · Cableado | Varios cables hacia el panel tienen longitud insuficiente. | Registrar los tramos, definir el recorrido y recablear con holgura de servicio, identificación y sujeción. Probar los circuitos afectados. |
| D-07 · Sensor de color | El soporte plástico está fracturado y torcido. | Fabricar una fijación reforzada, volver a alinear el sensor y comprobar la repetibilidad de detección. |

El diagnóstico inicial asignó P1 a los soportes de cámaras y el giro, P2 a los soportes de cilindros y P3 al empuje. El orden definitivo se revisará antes de intervenir, en particular por la expulsión de piezas y las fijaciones dañadas. [[AURA 2.0/00 Diagnóstico/Informe inicial de la celda#Qué falta comprobar o corregir|Registro de incidencias y comprobaciones]]

**Parada de banda por detección.** Probar en una estación la detención al detectar la pieza, la confirmación de su posición y la reanudación al liberar la estación. Evaluar en qué medida reduce los atascos y cómo afecta a las estaciones que comparten la banda.

**Plataforma modular lateral.** Evaluar una base común que permita fijar y reposicionar estaciones. Comprobar la compatibilidad con las dos bandas, la rigidez bajo las cargas previstas y el acceso antes de extenderla a otros conjuntos.

### Evidencia fotográfica

Las figuras 2 a 7 muestran el montaje documentado el 30 de noviembre. La galería del diagnóstico reúne las once fotografías asociadas a incidencias. Queda pendiente una toma específica de los soportes de cilindros (D-02). [[AURA 2.0/00 Diagnóstico/Informe inicial de la celda#Evidencia fotográfica|Galería completa]]

*Figura 1. Vista histórica de la célula antes de la integración de AURA 1.0*

![[AURA 1.0/TESIS - SICMA21/5. Documentacion Final/Defensa/Imagenes Presentacion/Imagenes Apoyo/Celula Inicial.jpg|420]]

Fuente · [[AURA 1.0/Index#Original SICMA21 mini production line|Archivo de defensa de AURA 1.0]]

*Figura 2. Montaje de uno de los soportes de cámara (D-01)*

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102002.png|300]]

*Figura 3. Estación de giro de la pieza (D-03)*

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130101905.png|300]]

*Figura 4. Conjunto de empuje (D-04)*

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102128.png|300]]

*Figura 5. Estaciones de perforado (D-05)*

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103043.png|300]]
![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103057.png|300]]

*Figura 6. Recorrido del cableado hacia el panel (D-06)*

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103249.png|300]]

*Figura 7. Soporte del sensor de color (D-07)*

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103341.png|300]]

### Qué haré yo

Documentaré el estado inicial, levantaré las medidas necesarias para contrastar el CAD con los montajes reales y prepararé las propuestas de intervención por estación. Registraré los cambios y los resultados de las pruebas, incluidos los pendientes, y actualizaré los planos y la documentación a medida que se validen los conjuntos.

**Por completar:** confirmar qué trabajos de diseño, fabricación, montaje, programación y pruebas asumiré directamente, y quién participará en las intervenciones eléctricas, la migración a Siemens y la integración con InduBrainAI.

### Plan de proyecto y Gantt orientativo

*S1* es la primera semana de trabajo con acceso confirmado a la célula. **■** indica trabajo previsto y **◆** indica un hito al cierre de la semana. Las doce semanas son una estimación inicial, sujeta a la disponibilidad de equipos, materiales y tiempo de intervención.

*Tabla 5. Gantt preliminar de AURA 2.0*

| Fase y actividad | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 | S9 | S10 | S11 | S12 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| F1 · Inspección, prueba inicial, medidas y contraste CAD | ■ | ■ |  |  |  |  |  |  |  |  |  |  |
| F1 · Diseño de soportes, giro y correcciones de estación |  | ■ | ■ |  |  |  |  |  |  |  |  |  |
| F1 · Fabricación, montaje, recableado y ajustes |  |  | ■ | ■ | ■ |  |  |  |  |  |  |  |
| F1 · Pruebas por estación y del ciclo de referencia |  |  |  | ■ | ◆ |  |  |  |  |  |  |  |
| F2 · Levantamiento de señales y selección de PLC y cámaras |  |  | ■ | ■ | ■ |  |  |  |  |  |  |  |
| F2 · Suministro de equipos y preparación de la migración |  |  |  |  | ■ | ■ |  |  |  |  |  |  |
| F2 · Migración de control, comunicaciones y visión en color |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| F2 · Caja de piezas, acabado y pruebas del sistema actualizado |  |  |  |  |  |  | ■ | ■ | ◆ |  |  |  |
| F3 · Definición de funciones y datos de InduBrainAI |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| F3 · Configuración y pruebas de integración |  |  |  |  |  |  |  |  |  | ■ | ■ |  |
| F3 · Demostración del ciclo y cierre documental |  |  |  |  |  |  |  |  |  |  | ■ | ◆ |

1. **Puesta a punto · S5.** Cerrar los ensayos de las estaciones intervenidas y registrar el funcionamiento del ciclo de referencia. Adelantar el levantamiento de señales durante esta fase. Usar los resultados de la puesta a punto como referencia para comprobar la migración.
2. **Actualización · S9.** Verificar el control Siemens, el intercambio de señales con los equipos afectados, la inspección en color y la recogida de piezas. Definir en paralelo los datos y las funciones de InduBrainAI para preparar la integración.
3. **Integración y entrega · S12.** Comprobar el intercambio acordado y ejecutar una demostración del ciclo. Consolidar planos, inventario, instrucciones de operación y registros de pruebas. Anotar los pendientes y su responsable.

**Por completar:** confirmar la fecha de S1, las personas responsables de cada fase y los plazos de suministro y montaje para convertir este Gantt en un calendario con fechas. [Tareas de la fase 1](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md) · [Registro de trabajo](../Tareas.md)
