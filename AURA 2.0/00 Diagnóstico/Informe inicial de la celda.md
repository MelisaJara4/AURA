---
tags:
  - aura
  - diagnostico
---

# Informe inicial de la celda

**Proyecto** · AURA 2.0  
**Fecha del registro fotográfico** · 30 de noviembre de 2026

Esta nota documenta el equipo identificado, las incidencias registradas al inicio de AURA 2.0 y las comprobaciones previstas para la puesta a punto. Las fotografías documentan la configuración y el estado visible de los conjuntos. Los problemas de funcionamiento se recogen según lo descrito en el diagnóstico y quedan pendientes de comprobación en pruebas con resultados registrados.

## Qué hay instalado

| Equipo o estación | Estado de partida | Comprobación pendiente |
| --- | --- | --- |
| Robot FANUC M-6iB | Identificado en la documentación de la célula. Valoración inicial favorable. | Confirmar el funcionamiento y la ejecución de las maniobras previstas. |
| Dos bandas transportadoras | Valoración inicial favorable. Se describe un avance continuo durante las operaciones de estación. | Comprobar cada banda y evaluar la repetibilidad de la posición de parada con pieza. |
| Estaciones de perforado y tolvas | Se registraron atascos en ambas estaciones y deformación de los soportes de sus cilindros. La bitácora indica diferencias entre las dos tolvas. | Medir y documentar cada estación por separado, verificar la alineación y contrastarla con el CAD. |
| Estación de giro | El mecanismo actual no completa de forma fiable el giro de 90°. | Confirmar la orientación de salida y la repetibilidad con piezas representativas. |
| Estación de empuje | Se registró la expulsión ocasional de piezas por el empuje del cilindro. | Identificar el conjunto afectado y comprobar el traslado controlado de la pieza. |
| Armario eléctrico y PLC OMRON | Se registraron cables de longitud insuficiente hacia el panel. La migración a Siemens está planificada. | Identificar los cables afectados y levantar las entradas, salidas y comunicaciones actuales. |
| Cámaras y sensor de color | Se registraron soportes de cámara deformados y un soporte de sensor fracturado y torcido. | Verificar las fijaciones, la alineación y el funcionamiento de detección e inspección. |

Fuentes de identificación y contraste · [Proyecto Aura](../../Proyecto%20Aura.md) · [Inventario de componentes CAD](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md) · [Bitácora del 27 de noviembre](../03%20Bit%C3%A1cora/2026-11-27.md)

## Qué falta comprobar o corregir

P1, P2 y P3 reproducen el orden de prioridad anotado durante el diagnóstico, con P1 como mayor prioridad registrada. Las incidencias sin un orden explícito figuran como «Por asignar». La prioridad de intervención deberá revisarse al comprobar el equipo.

| ID   | Prioridad registrada | Incidencia y efecto                                                                                                                                                                                        | Intervención propuesta                                                                                                                                        | Verificación pendiente                                                                                     | Evidencia                                        |
| ---- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| D-01 | P1                   | Se observó flexión en tres soportes impresos de cámara, dos horizontales iguales y uno vertical. El espesor y la rigidez del diseño se consideran causas probables de la pérdida de alineación bajo carga. | Rediseñar la geometría y los refuerzos para la carga real. Comparar un prototipo impreso reforzado con una alternativa metálica según rigidez, coste y plazo. | Comprobar la estabilidad de la fijación y del campo de visión con la cámara instalada.                     | [[#D-01 — Soportes de cámaras]]                  |
| D-02 | P2                   | Los soportes metálicos de los cilindros ceden bajo carga. La deformación observada se asocia con el roce en las guías de las tolvas.                                                                       | Sustituir o reforzar la geometría en S con un apoyo más rígido y revisar las dos tolvas por separado.                                                         | Comprobar la alineación, el recorrido libre y la ausencia de roces en cada estación.                       | Falta una fotografía específica de los soportes. |
| D-03 | P1                   | La pieza queda con un giro inferior a los 90° previstos. La fricción con el recubrimiento de la banda es la causa probable descrita en el diagnóstico.                                                     | Rediseñar la estación y comparar una pinza mecánica automática con una garra accionada por miniservo.                                                         | Medir la orientación de salida y comprobar la repetibilidad del giro durante ciclos consecutivos.          | [[#D-03 — Estación de giro]]                     |
| D-04 | P3                   | El empuje del cilindro desplaza la pieza con brusquedad y en ocasiones la expulsa de la trayectoria.                                                                                                       | Evaluar la regulación de la velocidad de avance, la geometría de contacto y la incorporación de una guía o retención.                                         | Comprobar que la pieza se mantiene guiada y llega a su destino durante ciclos consecutivos.                | [[#D-04 — Estación de empuje]]                   |
| D-05 | Por asignar          | En ambas estaciones de perforado la pieza llega descentrada o desplazada. Los elementos de inserción chocan con la pieza cuando no coinciden con los orificios y provocan atascos.                         | Revisar guías y topes de posicionamiento. Evaluar una parada de banda comandada por la detección y confirmar la posición antes del avance del cilindro.       | Verificar el centrado y la inserción sin atascos en cada estación. Registrar las diferencias entre tolvas. | [[#D-05 — Estaciones de perforado]]              |
| D-06 | Por asignar          | Varios cables llegan al panel con longitud insuficiente, lo que dificulta el acceso y la adaptación del montaje.                                                                                           | Inventariar los tramos afectados, definir el recorrido y sustituirlos por cables con holgura de servicio y sujeción apropiadas.                               | Comprobar identificación, continuidad, holgura y sujeción de los tramos intervenidos.                      | [[#D-06 — Cableado hacia el panel]]              |
| D-07 | Por asignar          | El soporte plástico del sensor de color está fracturado y torcido. La pérdida de alineación puede afectar la detección.                                                                                    | Sustituir el soporte por una fijación reforzada y reajustar la posición del sensor.                                                                           | Comprobar la estabilidad del montaje y la repetibilidad de detección con piezas representativas.           | [[#D-07 — Soporte del sensor de color]]          |

## Plan de puesta a punto

1. Confirmar el estado del robot, cada transportador y cada estación. Registrar las medidas reales, la condición inicial y la evidencia por incidencia.
2. Revisar primero los conjuntos con fijaciones deterioradas y preparar prototipos para los soportes y el giro. Resolver el posicionamiento y el empuje antes de probar la secuencia de transporte con piezas.
3. Evaluar dos mejoras transversales. La primera es detener y reanudar la banda según la posición de la pieza y el estado de la estación. La segunda es una plataforma modular lateral para unificar los puntos de anclaje. Antes de adoptarlas, comprobar respectivamente la coordinación entre estaciones y la compatibilidad con las dimensiones, las cargas y el acceso de mantenimiento.
4. Registrar las intervenciones y repetir las pruebas por estación antes de ensayar la secuencia completa. Anotar el equipo, la condición de prueba, el resultado y los pendientes.

Seguimiento · [Tareas de la fase 1](../04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md) · [Registro de AURA 2.0](../Tareas.md) · [Informe inicial del proyecto](../06%20Entregables/Informe%20inicial%20del%20proyecto%20AURA%202.0.md)

## Evidencia fotográfica

### D-01 — Soportes de cámaras

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102002.png|280]]
![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102015.png|280]]
![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102024.png|280]]

### D-03 — Estación de giro

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130101905.png|280]]
![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130101936.png|280]]

### D-04 — Estación de empuje

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102057.png|280]]
![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130102128.png|280]]

### D-05 — Estaciones de perforado

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103043.png|280]]
![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103057.png|280]]

### D-06 — Cableado hacia el panel

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103249.png|280]]

### D-07 — Soporte del sensor de color

![[AURA 2.0/00 Diagnóstico/attachments/Pasted image 20261130103341.png|280]]
