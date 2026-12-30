# Inicio · AURA

[Alcance y fases](Proyecto%20Aura.md) · [Índice AURA 2.0](AURA%202.0/%C3%8Dndice%20AURA%202.0.md) · [Registro de trabajo](AURA%202.0/Tareas.md)

## Pendientes activos

> [!todo]- Ver pendientes por nota de origen
> Marca la casilla aquí o en la nota de origen. Cuando haya una fecha límite acordada, añádela con `📅 AAAA-MM-DD`.
>
> ```tasks
> not done
> path includes AURA 2.0/
> description regex matches /\S/
> group by backlink
> sort by due
> ```

## Trabajo reciente

![[AURA 2.0/01 Plan/Trabajo reciente.base#Trabajo reciente]]

## Temas

- [Diagnóstico de la celda](AURA%202.0/00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md) · Estado inicial, incidencias D-01 a D-07 y fotos.
- [Puesta a punto](AURA%202.0/04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md) · Mecánica, tolvas, estación de giro y cableado. [Inventario CAD](AURA%202.0/04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md).
- [Visión artificial](AURA%202.0/04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Comparativa%20de%20c%C3%A1maras%20para%20AURA%202.0.md) · Selección de cámaras, [red y PLC](AURA%202.0/04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md) y [cotización v2.0](AURA%202.0/04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/COTIZACION%20v2.0.md).
- **SCADA** · [Ignition Perspective](AURA%202.0/04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Perspective%20v0.2%20-%20Dise%C3%B1o%20y%20pruebas.md), [migración a FUXA](AURA%202.0/04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20FUXA/Migraci%C3%B3n%20del%20SCADA%20a%20FUXA.md) y [comparativa de alternativas](AURA%202.0/02%20Investigaci%C3%B3n/Comparativa%20de%20software%20SCADA%20para%20AURA%202.0.md).
- [InduBrainAI](AURA%202.0/04%20Implementaci%C3%B3n/Fase%203%20-%20InduBrainAI/Plan%20de%20acceso%20a%20datos%20de%20AURA%20para%20InduBrainAI.md) · Histórico de Ignition y piloto de solo lectura.
- [AURA 1.0](AURA%201.0/Index.md) · Tesis, planos originales y [programas de la celda](AURA%201.0/Index.md#Cell%20software).

## Capturar trabajo

- **Bitácora de hoy** · Ejecuta `Daily notes: Open today's daily note`. Las nuevas notas se crean en `AURA 2.0/03 Bitácora` con la [plantilla de bitácora](Plantillas/Bit%C3%A1cora%20diaria.md).
- **Pendiente** · Añade `- [ ]` seguido de una acción en la nota de AURA 2.0 donde surgió. La casilla aparece en esta página.
- **Informe** · Crea una nota en `AURA 2.0/06 Entregables` y usa `Templates: Insert template` para insertar la [plantilla de informes](Plantillas/Plantilla%20de%20informes.md).

## Ideas para automatizar

1. **Agenda semanal de pendientes.** Usar las fechas acordadas y una etiqueta `#en-espera` para ver qué vence en los próximos siete días y qué depende de una compra, respuesta o acceso a la celda.
2. **Registro de pruebas por estación.** Crear una plantilla con estación, versión de PLC o SCADA, criterio de aceptación, resultado y evidencia. Una Base en `05 Pruebas` mostraría qué se ha comprobado y qué sigue pendiente.
3. **Resumen semanal.** Preparar un borrador a partir de la bitácora, las tareas cerradas y las pruebas registradas. Incluir avances, bloqueos y tres próximos pasos con enlaces a las notas de origen.
