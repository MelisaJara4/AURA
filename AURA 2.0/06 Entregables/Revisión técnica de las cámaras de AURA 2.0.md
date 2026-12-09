# Revisión técnica de las cámaras de AURA 2.0

*Documentación de los equipos instalados y recomendación de renovación por estación*

| Campo | Dato |
| --- | --- |
| Tipo de documento | Informe técnico |
| Versión | 1.0 |
| Fecha | 4 de diciembre de 2026 |
| Organización | SICMA21 |

## Control de documento

*Tabla 1. Historial de versiones*

| Versión | Fecha | Descripción del cambio |
| --- | --- | --- |
| 1.0 | 4 de diciembre de 2026 | Revisión documental y recomendación por estación. |

## Índice

- [[#Control de documento]]
- [[#Resumen ejecutivo]]
- [[#Introducción y objetivo]]
- [[#Alcance y supuestos]]
- [[#Descripción y desarrollo]]
- [[#Análisis y resultados]]
- [[#Conclusiones y recomendaciones]]
- [[#Referencias]]

## Resumen ejecutivo

Recomiendo incorporar visión en color en la primera estación que tenga que distinguir piezas o defectos por su color. Si esa inspección se realiza en las estaciones 2 o 4, la In-Sight Micro de esa estación debe sustituirse porque solo captura imágenes en escala de grises. Si ambas estaciones requieren color, se justifica cambiar las dos. Mantendría inicialmente la Checker 3G1 de la estación 7 si la comprobación de posición de la pieza sobre el cubo sigue siendo la única tarea y supera las pruebas con piezas representativas.

## Introducción y objetivo

AURA 2.0 prevé incorporar visión en color y migrar el control a Siemens. El TFG de AURA 1.0 indica que las señales de inspección quedaron conectadas al PLC, con la programación pendiente de completar (Villegas Zapata, 2025, cap. 7, p. 170 impresa). Esta revisión determina en qué condiciones conviene recuperar o sustituir las cámaras existentes. [Proyecto Aura](../../Proyecto%20Aura.md)

## Alcance y supuestos

Se revisan dos In-Sight Micro en la banda 1 y una Checker 3G1 en la banda 2. La evaluación se basa en los esquemas, las fotos del diagnóstico y la documentación de Cognex. Quedan por comprobar las placas y el firmware instalado, los trabajos guardados, el rendimiento en la célula y la disponibilidad de repuestos. El alcance del proyecto aún debe concretar qué inspección requiere color en cada estación. [Diagnóstico de la celda](../00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md) · [Informe inicial de AURA 2.0](Informe%20inicial%20del%20proyecto%20AURA%202.0.md)

## Descripción y desarrollo

### Cognex In-Sight Micro · Banda 1, estaciones 2 y 4

El esquema asigna a ambas unidades el tipo `821-0002-5R A`. Cognex asocia `821-0002-5R` con seis modelos posibles (1020, 1050, 1100, 1110, 1400 y 1410) y con la familia de firmware hasta 4.10.x. Los seis comparten CCD de 1/3″, **640 × 480 píxeles en escala de grises de 8 bits**, óptica C/CS intercambiable, Ethernet 10/100 con PoE, entrada de disparo y dos salidas discretas. La ficha de la variante de 64 MB indica entre **57 y 60 imágenes/s** a cuadro completo según el modelo y bajo las condiciones de adquisición del fabricante. [Cognex, identificación del hardware, p. 1](https://www.cognex.com/support/downloads/ns/1/11/33/597-0137-01.pdf#page=1) · [Cognex, especificaciones generales, tabla 3-1](https://www.cognex.com/support/downloads/ns/1/11/35/Micro_all_ss.pdf#page=1) · [Cognex, firmware por tipo de hardware](https://docs.cognex.com/is_611/web/EN/ise/Content/User_Interface/FirmwareVersions_4xx.htm)

Su óptica ajustable y sus disparos permiten reutilizarlas para presencia, forma u orientación si hay contraste suficiente y el detalle más pequeño se distingue con el campo de visión real. Para la migración a Siemens, Cognex documenta PROFINET con firmware 4.x y GSDML V2.3. La integración depende de comprobarlo con la CPU y la versión de TIA Portal elegidas. Las salidas discretas también permiten transmitir el resultado OK/NG si basta con ese dato. [Cognex, PROFINET con firmware 4.x](https://docs.cognex.com/is_631/web/en/ise/content/Communications_Reference/PROFINET_Comms_FW4x.htm) · [Cognex, conexiones y especificaciones](https://www.cognex.com/support/downloads/ns/1/11/35/Micro_all_ss.pdf#page=2)

### Cognex Checker 3G1 · Banda 2, estación 7

La referencia de catálogo es `C3G1-21G-U00`. Integra óptica, iluminación roja, verde y cian, y herramientas de presencia o medición. La ficha especifica lente estándar de **5,8 mm**, **24 V CC**, protección **IP67**, dos salidas discretas y ocho trabajos seleccionables. La configuración se realiza por USB o con SensorView. La iluminación de varios colores por sí sola no acredita adquisición RGB. La guía sí documenta la revisión de capturas con *Filmstrip*, mientras que la guía de producto atribuye PROFINET y el almacenamiento FTP a la serie 4G. [Cognex, ficha Checker 3G, p. 5 del PDF](https://www.artisantg.com/info/Cognex_3G1_Datasheet_2015812115017.pdf#page=5) · [Cognex, guía de usuario, pp. 30–39 impresas](https://manualzz.com/doc/1896796/cognex-checker-3g-series-user-s-guide) · [Cognex, comparación de modelos, p. 9 impresa](https://www.artisantg.com/info/Cognex_3G1_Datasheet2_2015812115017.pdf#page=10)

Es una opción razonable para verificar la posición de la pieza superior y enviar un resultado al PLC por señales discretas. La guía original enumera versiones antiguas de Windows. Conviene comprobar que se puede abrir, guardar y restaurar el trabajo con el equipo de mantenimiento disponible antes de depender de ella. La documentación consultada deja por confirmar el estado comercial y de soporte de las referencias exactas de ambas familias. [Cognex, guía de usuario, pp. 8–9 impresas](https://manualzz.com/doc/1896796/cognex-checker-3g-series-user-s-guide) · [Portal de soporte Checker](https://support.cognex.com/en/products/checker) · [Portal de soporte In-Sight Micro 1000](https://support.cognex.com/en/products/in-sight-micro-1000)

## Análisis y resultados

*Tabla 2. Criterios de conservación o sustitución*

| Equipo | Conservar si | Sustituir si |
| --- | --- | --- |
| In-Sight Micro, cada estación por separado | La inspección geométrica es repetible al ritmo real y funciona la integración elegida con Siemens. | Hace falta medir color, detectar un detalle que el sistema óptico no resuelve o usar una interfaz que la instalación no puede mantener. |
| Checker 3G1 | Distingue piezas bien y mal colocadas con repetibilidad, y el equipo puede mantener el trabajo y leer el resultado desde el PLC. | Se necesita color, trazabilidad automática con imágenes por pieza, comunicación directa PROFINET, o falla la repetibilidad tras corregir montaje e iluminación. |

El diagnóstico D-01 registra flexión en los tres soportes. Una cámara nueva sobre una fijación que se mueve puede dar resultados igualmente variables. Comparar las cámaras con un soporte rígido, iluminación controlada y las mismas piezas permitirá atribuir los fallos al montaje, al programa o a la capacidad de la cámara. [Diagnóstico, D-01](../00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md)

## Conclusiones y recomendaciones

### Veredicto

**Renovación selectiva.** Priorizaría una cámara en color en la estación con la necesidad más clara. Mantendría las unidades que cumplan su inspección, puedan mantenerse y se integren con el PLC. Ampliaría la sustitución a las demás estaciones cuando lo justifiquen sus requisitos o sus resultados de prueba.

### Siguientes pasos

- [ ] Confirmar por estación el defecto mínimo, el área a inspeccionar, la distancia de trabajo, el tiempo de ciclo y si el color, las mediciones o las imágenes archivadas forman parte del criterio de aceptación.
- [ ] Leer el modelo y firmware de las In-Sight, recuperar los trabajos disponibles y verificar el método de configuración de la Checker.
- [ ] Probar con un soporte estable y piezas conformes y defectuosas. Registrar falsos rechazos, defectos aceptados, tiempo de respuesta y resultados que llegan al PLC. Acordar los límites de aceptación antes de comparar con una cámara candidata.

## Referencias

- Cognex Corporation. (s. f.). [*In-Sight Micro Series Vision System Installation Manual*, versión 6.5.1](https://docs.cognex.com/is_651/ISE/EN/Manuals/isMicroinst.pdf) y [addendum de identificación 597-0137-01](https://www.cognex.com/support/downloads/ns/1/11/33/597-0137-01.pdf#page=1).
- Cognex Corporation. (s. f.). [*Checker 3G Vision Sensors*, ficha técnica](https://www.artisantg.com/info/Cognex_3G1_Datasheet_2015812115017.pdf) y [*Checker 3G Series User’s Guide*, copia del proyecto](../../AURA%201.0/TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/2.%20Planos%20Electricos/Manuales%20Electricos/Checker%203G1%20Manual.pdf).
- Cognex Corporation. (s. f.). [*Transferring Data With an In-Sight Vision System via PROFINET – In-Sight 4.x.x Firmware*](https://docs.cognex.com/is_631/web/en/ise/content/Communications_Reference/PROFINET_Comms_FW4x.htm).
- Villegas Zapata, A. M. (2025). [*Diseño y puesta a punto de una célula robótica industrial_Integración de las capas de Campo, Control y Supervisión*](../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf), PDF pp. 42, 44, 48 y 172, y [*Planos Electricos Celulá Fanuc_Sicma21 - Andrés Villegas*](../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Planos%20Electricos%20Celul%C3%A1%20Fanuc_Sicma21%20-%20Andr%C3%A9s%20Villegas.pdf), pp. 52 y 56.
