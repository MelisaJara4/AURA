# AURA

**AURA (Aula de Uso Robótico y Automático)** es el proyecto de recuperación y modernización de la célula didáctica de SICMA21 para la formación en robótica y automatización industrial. La célula reproduce una línea de producción a escala en la que un robot FANUC y dos bandas transportadoras trasladan piezas entre estaciones de inspección y clasificación.

## Qué contiene el repositorio

- **AURA 1.0** reúne el trabajo original de puesta en marcha de la célula, documentado en el TFG de Andrés Mauricio Villegas Zapata. Incluye la tesis, los planos mecánicos y eléctricos, los modelos CAD y los proyectos originales del PLC OMRON, el robot FANUC y el SCADA Ignition Vision. [Índice de AURA 1.0](AURA%201.0/Index.md)
- **AURA 2.0** documenta el diagnóstico, las intervenciones, las pruebas y los entregables de la modernización. Incluye la propuesta de visión artificial y el trabajo de simulación del SCADA con Ignition Perspective y FUXA. [Índice de AURA 2.0](AURA%202.0/%C3%8Dndice%20AURA%202.0.md)

## Fases de AURA 2.0

1. **Puesta a punto.** Corregir las incidencias mecánicas y de cableado, ajustar las tolvas y la estación de giro, y comprobar el funcionamiento del robot y de las bandas. [Diagnóstico de la célula](AURA%202.0/00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md)
2. **Actualización.** Incorporar visión artificial en color para la inspección de piezas y verificar su integración con el PLC original OMRON CJ1M-CPU21. [Mapa de comunicaciones de las cámaras](AURA%202.0/04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md)
3. **Integración con InduBrainAI.** Definir qué datos de la célula se necesitan y preparar un piloto de acceso de solo lectura al histórico de Ignition. [Plan de acceso a datos](AURA%202.0/04%20Implementaci%C3%B3n/Fase%203%20-%20InduBrainAI/Plan%20de%20acceso%20a%20datos%20de%20AURA%20para%20InduBrainAI.md)

## Cómo consultar el proyecto

Abre la raíz del repositorio como bóveda en Obsidian. La página de inicio reúne las tareas abiertas, el trabajo reciente y los accesos por tema. [Inicio de AURA](Inicio%20-%20AURA.md)

Para revisar los objetivos y las decisiones de alcance, consulta [Proyecto AURA](Proyecto%20Aura.md). Los avances y los resultados de las comprobaciones se recogen en el [registro de trabajo](AURA%202.0/Tareas.md).
