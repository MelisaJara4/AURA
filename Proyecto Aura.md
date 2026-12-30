---
aliases:
  - Proyecto AURA
  - Aula de Uso Robótico y Automático
tags:
  - aura
  - robotica-industrial
  - automatizacion-industrial
---

# Proyecto AURA

AURA (Aula de Uso Robótico y Automático) es el proyecto de recuperación y modernización de la célula didáctica de SICMA21. La célula simula una línea de producción en la que un robot FANUC y dos bandas transportadoras intervienen en el traslado, la inspección y la clasificación de piezas.

## Antecedentes y estado actual

**AURA 1.0** reúne el trabajo previo sobre la célula, incluido el TFG «Diseño y puesta a punto de una célula robótica industrial» de Andrés Mauricio Villegas Zapata. El trabajo integró las capas de campo, control y supervisión. El [[AURA 1.0/Resumen del Proyecto V1.0|resumen del TFG]] recoge los resultados de las pruebas y señala que quedó pendiente completar la programación de las cámaras de inspección. El [[AURA 1.0/Index|índice de AURA 1.0]] reúne la tesis, los planos y los archivos de referencia.

**AURA 2.0** retoma la célula para recuperar su funcionamiento según los criterios del diseño original, actualizar componentes y preparar su integración con InduBrainAI. El funcionamiento actual del robot y de las bandas está pendiente de confirmación. El [[AURA 2.0/00 Diagnóstico/Informe inicial de la celda|informe inicial de la celda]] recoge las primeras observaciones sobre el estado del equipo.

## Alcance por fases

### Fase 1 — Puesta a punto

- Corregir las deficiencias mecánicas y asegurar los componentes sueltos o sin fijación adecuada.
- Ajustar las tolvas y corregir el giro del bloque.
- Sustituir los cables que resulten demasiado cortos.
- Comprobar el funcionamiento del robot, las bandas y los mecanismos intervenidos. Registrar qué se comprobó, el resultado observado y los puntos pendientes de verificación.

### Fase 2 — Actualización de la célula

- Mantener en servicio el PLC original OMRON CJ1M-CPU21 y verificar sus señales y comunicaciones para integrar la visión. La migración a un PLC Siemens queda aplazada.
- Incorporar una caja para las piezas y aplicar las mejoras estéticas previstas.
- Incorporar cámaras de visión artificial en color y comprobar su funcionamiento en la inspección de piezas.

### Fase 3 — Integración con InduBrainAI

- Definir qué funciones y datos se integrarán con InduBrainAI.
- Implementar la conexión con la célula y documentar la configuración y los resultados de las pruebas de integración.

## Seguimiento

- [[AURA 2.0/Índice AURA 2.0|Índice de AURA 2.0]] reúne la documentación de diagnóstico, implementación y pruebas.
- [Inicio de AURA](Inicio%20-%20AURA.md) reúne los pendientes activos, el trabajo reciente y los accesos por tema.
