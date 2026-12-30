# Índice AURA 2.0

[Inicio de AURA](../Inicio%20-%20AURA.md) · Pendientes activos, trabajo reciente y accesos por tema.

Consulta el [[Proyecto Aura|alcance y las fases]], sigue las [tareas de puesta a punto](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md) y documenta los resultados en el [registro de trabajo de AURA 2.0](Tareas.md). Para consultar la tesis, los planos y el estado original de la línea, abre el [índice de AURA 1.0](../AURA%201.0/Index.md).

Los proyectos originales del PLC OMRON, el robot FANUC, OPC UA e Ignition están enlazados en [Software de la celda](../AURA%201.0/Index.md#Cell%20software).

## Diagnóstico y planificación

- [Informe inicial de la celda](00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md) · Inventario, incidencias D-01 a D-07, comprobaciones pendientes y galería fotográfica.
- [Informe inicial del proyecto AURA 2.0](06%20Entregables/Informe%20inicial%20del%20proyecto%20AURA%202.0.md) · Resumen del estado de partida, objetivos, soluciones propuestas y Gantt preliminar de doce semanas.
- [Presentación inicial del proyecto AURA 2.0 en Canva](https://canva.link/ia5pd8o6368s5vg) · Ocho diapositivas sobre el diagnóstico, las fases, los hitos y los criterios de validación.
- [Reunión del 11 de diciembre de 2026](03%20Bit%C3%A1cora/reuni%C3%B3n%20del%2011%20de%20diciembre%20de%202026.md) · Propuesta de prototipo modular, prueba de cámaras en color e histórico de ciclos.

## Investigación

- [Comparativa de software SCADA para AURA 2.0](02%20Investigaci%C3%B3n/Comparativa%20de%20software%20SCADA%20para%20AURA%202.0.md) · Ignition Trial, alternativas gratuitas y compatibilidad con las 15 pantallas Vision del proyecto actual.
- [Comparativa de cámaras para AURA 2.0](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Comparativa%20de%20c%C3%A1maras%20para%20AURA%202.0.md) · Cuatro conjuntos, precios para tres estaciones y comprobación del campo de visión con los objetivos Fujinon de 16 mm y Basler de 8 mm.
- [Revisión técnica de las cámaras de AURA 2.0](06%20Entregables/Revisi%C3%B3n%20t%C3%A9cnica%20de%20las%20c%C3%A1maras%20de%20AURA%202.0.md) · Documentación de Cognex y criterios para conservar o sustituir cada cámara.
- [[Documentación del FANUC M-6iB]] con la ficha técnica y los manuales de la unidad mecánica.

## Dónde guardar cada archivo

| Carpeta | Qué guardar |
| --- | --- |
| `00 Diagnóstico` | Inventario del equipo instalado, estado inicial de la celda, incidencias y fotos de partida. |
| `01 Plan` | [Vista de trabajo reciente](../Inicio%20-%20AURA.md#Trabajo%20reciente), con enlaces a las notas de AURA 2.0. |
| `02 Investigación` | Fichas técnicas, manuales, comparativas y notas de investigación. Registra la fuente y la fecha de consulta cuando corresponda. |
| [03 Bitácora](03%20Bit%C3%A1cora/) | Una nota por sesión de trabajo con fecha, observaciones, decisiones y próximos pasos. Enlaza los archivos y pruebas de esa sesión. |
| `04 Implementación` | Notas de cambios y archivos editables, como CAD, esquemas y proyectos de PLC. Usa la carpeta de la fase correspondiente. |
| `05 Pruebas` | Procedimientos de validación, condiciones de prueba, resultados y evidencias. Indica qué se comprobó y qué queda pendiente. |
| `06 Entregables` | Informes, planos exportados y paquetes de entrega con su fecha o versión. |

## Fases de implementación

- **Fase 1 - Puesta a punto**. Correcciones mecánicas, tolvas, giro del bloque y cableado.
  - [Inventario de componentes CAD](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md). BOM de SOLIDWORKS y registro enlazado de piezas y ensamblajes por carpeta.
  - [Propuesta de electroimán para la estación de giro de la banda 1](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Propuesta%20de%20electroim%C3%A1n%20para%20la%20estaci%C3%B3n%20de%20giro%20de%20la%20banda%201.md). Montaje, materiales para cotizar y comprobaciones del prototipo.
  - [Propuesta de organización del CAD en SOLIDWORKS](06%20Entregables/CAD/Propuesta%20de%20organizaci%C3%B3n%20del%20CAD%20en%20SOLIDWORKS.md). Propuesta inicial archivada con enlaces a los archivos CAD actuales.
- **Fase 2 - Actualizaciones**. Integración de visión en color con el PLC OMRON original y caja de piezas.
  - [Plan de migración del SCADA de Vision a Perspective](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Plan%20de%20migraci%C3%B3n%20del%20SCADA%20de%20Vision%20a%20Perspective.md). Inventario de las 15 ventanas, reutilización de los tags y plan de pruebas y seguridad.
  - [Inventario de fuentes Vision](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Inventario%20de%20fuentes%20Vision.md). Ventanas, señales y comparación del ZIP original con el respaldo de Ignition.
  - [Perspective v0.1 e instrucciones de banco](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Instrucciones%20de%20importaci%C3%B3n%20y%20pruebas.md). Guía del paquete inicial, sus cinco páginas, diez popups y 103 tags de memoria.
  - [Diseño y pruebas de Perspective v0.2 y v0.2.1](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Perspective%20v0.2%20-%20Dise%C3%B1o%20y%20pruebas.md). En v0.2.1 se comprobaron las seis páginas, diez popups y cuatro filas de auditoría SQLite en el banco 8089.
  - [Perspective v0.2.2 y vista de proceso según el P&ID](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Perspective%20v0.2%20-%20Dise%C3%B1o%20y%20pruebas.md#v0.2.2%20-%20Vista%20de%20proceso%20seg%C3%BAn%20P%26ID%20%2829-12-2026%29). Los 103 tags de simulación se verificaron en 8090. Queda pendiente instalar esa versión y comprobar el renderizado y los popups.
  - [Migración del SCADA a FUXA](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20FUXA/Migraci%C3%B3n%20del%20SCADA%20a%20FUXA.md). Copia de banco con 103 tags del CJ1M y las 15 pantallas Vision recreadas.
  - [Mapa de comunicaciones de las cámaras](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md). Red de visión PoE e intercambio con el OMRON CJ1M-CPU21 mediante KepServerEX y Toolbus.
  - Resumen de comunicaciones de las cámaras AURA 2.0 v2.4 en [PDF](06%20Entregables/Resumen%20de%20comunicaciones%20de%20las%20c%C3%A1maras%20AURA%202.0%20v2.4.pdf) y [Word editable](06%20Entregables/Resumen%20de%20comunicaciones%20de%20las%20c%C3%A1maras%20AURA%202.0%20v2.4.docx). Esquema ilustrado, IP propuestas y comprobaciones del piloto.
  - [Cotización de cámaras v2.0](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/COTIZACION%20v2.0.md). Solicitud de oferta para tres Basler a2A1920-51gcBAS con objetivos, switch PoE con fuente y cuatro latiguillos de visión.
  - [Cotización inicial de cámaras](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/COTIZACION.md). Selección preliminar Daheng y Basler para consultar como antecedente.
- **Fase 3 - InduBrainAI**. Documentación de la integración con la celda.
  - [Plan de acceso a datos de AURA para InduBrainAI](04%20Implementaci%C3%B3n/Fase%203%20-%20InduBrainAI/Plan%20de%20acceso%20a%20datos%20de%20AURA%20para%20InduBrainAI.md). Histórico de Ignition y SQLite de AURA 1.0, piloto de solo lectura y registro de ciclos para la migración a Siemens.

## Cómo registrar el trabajo

Pon la fecha al inicio de las notas de sesión y de las pruebas, por ejemplo `AAAA-MM-DD - Prueba de tolva.md`. Guarda fotos y capturas junto al informe o prueba que documentan. Si un tema acumula varios archivos, crea una subcarpeta con su nombre, por ejemplo `02 Investigación/Visión artificial`.

Para un cambio de tolva, anota la incidencia en el diagnóstico, registra la intervención en la bitácora y enlaza desde allí el diseño en la Fase 1 y el resultado en Pruebas. Actualiza el pendiente en las [tareas de la fase 1](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md).

Para redactar un informe técnico, de viabilidad o de avance, usa la [plantilla de informes](../Plantillas/Plantilla%20de%20informes.md).
