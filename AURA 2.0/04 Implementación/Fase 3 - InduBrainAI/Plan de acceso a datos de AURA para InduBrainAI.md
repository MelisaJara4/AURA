# Plan de acceso a datos de AURA para InduBrainAI

*Propuesta técnica · v0.1 · 16 de diciembre de 2026*

## Resumen

AURA 1.0 documenta un SCADA Ignition con una base local SQLite, un histórico de variables y un registro de alarmas. La integración con MES y ERP quedó como trabajo futuro. Para InduBrainAI, el primer paso es recuperar una muestra real de contadores y alarmas, publicarla como archivos de solo lectura y comprobar qué análisis permite. La alimentación periódica puede usar el mismo contrato al migrar de OMRON a Siemens. [TFG, §3.9.1, pp. 139–148 (PDF 141–150)](../../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf#page=141) · [TFG, cap. 7, p. 170 (PDF 172)](../../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf#page=172)

## Qué quedó documentado

| Componente | Evidencia |
| --- | --- |
| Control y supervisión | OMRON CJ1M-CPU21 → Toolbus serie → KepServerEX 6 → OPC UA → Ignition. El proyecto de Ignition se llama `SCADA_CELULA_SICMA21` y su proveedor de tags, `Sicma21_TagsProvider`. |
| Base de datos | `Sicma21_DB_Local` es el nombre de la conexión SQLite en Ignition. La figura 142 muestra una URL JDBC con una ruta de ejemplo. La ruta real del archivo se debe confirmar en la PC Station. |
| Variables históricas | `Historian_Sicma21` usa esa conexión. El TFG documenta particiones mensuales y una retención de un año. Easy Chart muestra `STAT_BLUE_CNT`, `STAT_RED_CNT` y `STAT_GREEN_CNT`. Para `STAT_BLUE_CNT` consta registro por cambio con un intervalo mínimo de 1 s. |
| Alarmas | `Alarmas_SICMA21` registra activación, reconocimiento y restablecimiento. Las señales documentadas incluyen `SCD_EST_ALM` y `SCD_EST_FAULT`. |
| Auditoría de usuarios | `Audit_SICMA21` también escribe en SQLite. El piloto publica únicamente datos del proceso, mediante una lista explícita de campos. |
| MES y visión | La tesis deja MES y ERP como ampliaciones. El mapa de intercambio incluye señales de inspección OK/NG, pero la programación de cámaras quedó incompleta. La trazabilidad individual por pieza requiere validación. |

[TFG, §3.6, pp. 82–84 (PDF 84–86)](../../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf#page=84) · [TFG, §3.9.1, pp. 139–148 (PDF 141–150), figuras 139–156](../../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf#page=141)

La revisión del árbol de AURA 1.0 y de los listados de los ZIP históricos y los RAR de planos encontró documentación, capturas y diagramas. No se localizó un fichero SQLite operativo, un volcado de registros, un respaldo `.gwbk` ni un proyecto ejecutable de Ignition o KepServerEX. El fichero de intercambio de Excel contiene inventario y fichas de señales. Para identificar los tags desplegados, la referencia documental más directa es la tabla de §3.6, y la fuente de verificación será el Gateway. Siguen pendientes la versión instalada, el estado de las conexiones, el rango de fechas y la cobertura real de cada tag. [Índice de AURA 1.0](../../../AURA%201.0/Index.md) · [Fichero_Intercambio_CelulaFanuc_V1.xlsx](../../../AURA%201.0/TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/Fichero_Intercambio_CelulaFanuc_V1.xlsx)

## Plan de ejecución

**Flujo propuesto** · Ignition/SQLite → exportador controlado → archivos o almacén analítico → InduBrainAI con acceso de lectura.

1. **Recuperar los datos.** Localizar la PC Station o su copia de seguridad. En el Gateway, verificar la versión, la conexión `Sicma21_DB_Local`, su URL JDBC y los dos proveedores históricos. Obtener un respaldo de configuración del Gateway y una copia consistente de SQLite por separado. Registrar el primer y último dato útil por fuente. Priorizar la recuperación por la retención documentada. [Respaldo del Gateway de Ignition](https://docs.inductiveautomation.com/docs/8.1/platform/gateway/gateway-backup-and-restore) · [API de copia de SQLite](https://www.sqlite.org/backup.html)
2. **Probar el análisis con una sesión real.** Exportar los tres contadores y las alarmas en dos CSV, con diccionario de campos y manifiesto, a una carpeta de solo lectura para el agente. Si Ignition está disponible, probar las consultas del historiador y del journal compatibles con la versión instalada. Si solo se recupera SQLite, consultar una copia consistente fuera de la red de control. Si no quedan registros, preparar el contrato con datos marcados como simulados y usar la primera sesión autorizada de la célula como prueba con datos reales. [Consulta del histórico de tags en Ignition 8.1](https://docs.inductiveautomation.com/docs/8.1/appendix/scripting-functions/system-tag/system-tag-queryTagHistory) · [Consulta del journal de alarmas en Ignition 8.1](https://docs.inductiveautomation.com/docs/8.1/appendix/scripting-functions/system-alarm/system-alarm-queryJournal)
3. **Automatizar cuando el piloto esté validado.** Ejecutar un exportador en la zona autorizada y publicar lotes hacia un almacén analítico fuera de OT, a través de la separación de redes aprobada. Probar una frecuencia inicial de cinco minutos. Usar ventanas acotadas con solape para recuperar llegadas tardías, una clave estable para deduplicar y un punto de control que avance tras publicar el lote. El agente usa su propia identidad de lectura en el almacén, mediante vistas o una API autenticada con filtros por fecha y célula. La red de control queda inaccesible desde el agente. [NIST SP 800-82 Rev. 3, segmentación de red y DMZ (PDF p. 103)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf#page=103)
4. **Añadir trazabilidad al migrar a Siemens.** Mantener los identificadores analíticos y cambiar su correspondencia con los tags de origen. Diseñar eventos de inicio, paso por estación, inspección y finalización o interrupción, con un `cycle_id` único que sobreviva a reinicios o incorpore un identificador de ejecución y un número de secuencia. Capturar los eventos en origen y conservarlos hasta que la adquisición pueda recogerlos, incluso si llegan varios entre lecturas. El histórico externo guarda el registro por pieza y enlaza las imágenes mediante `image_id`. [Fases de AURA](../../../Proyecto%20Aura.md#Alcance%20por%20fases) · [Propuesta de histórico de ciclos del 11 de diciembre](../../03%20Bit%C3%A1cora/reuni%C3%B3n%20del%2011%20de%20diciembre%20de%202026.md#Preparar%20el%20hist%C3%B3rico%20al%20programar%20el%20PLC)

## Contrato de datos propuesto

| Conjunto | Una fila por | Campos mínimos |
| --- | --- | --- |
| `tag_samples` | Muestra histórica observada | `cell_id`, `tag_key`, `source_tag`, `ts_utc`, `value`, `quality`. El diccionario registra tipo, unidad y correspondencia con OMRON o Siemens. |
| `alarm_events` | Activación, reconocimiento o restablecimiento | `cell_id`, `alarm_id`, `source`, `event_type`, `ts_utc`, `severity`. La clave de publicación distingue las transiciones de una misma alarma. |
| `cycle_events` | Evento de un ciclo, tras validar Siemens | `cell_id`, `cycle_id`, `event_seq`, `ts_utc`, `event_type`, `station_id`, `result`, `image_id` opcional. |

El manifiesto de cada lote registra la versión del contrato, el origen, el periodo UTC, la fecha de extracción, el número de filas y las lagunas conocidas. Usar marcas originales convertidas a UTC y conservar la calidad cuando esté disponible. La falta de datos, la mala calidad y los reinicios de contador deben quedar visibles. Calcular cantidades con incrementos de contador tras validar su significado y sus reinicios. Tratar un tramo ambiguo como dato incompleto. Medir duración de alarmas con activación y restablecimiento. Los ciclos e inspecciones por pieza requieren sus eventos de origen.

## Validación del piloto

- [ ] Recuperar la configuración y una copia de datos. Registrar versiones, rango histórico, tags disponibles y ausencia de fuentes si corresponde.
- [ ] Comparar una sesión real con Easy Chart y el Alarm Journal. Cuadrar incrementos por color y transiciones de las alarmas observadas. Si solo hay una copia SQLite, contrastar el CSV con consultas independientes sobre esa copia y dejar pendiente el cotejo con las pantallas.
- [ ] Repetir la exportación y comprobar que conserva los conteos sin duplicar registros. Probar en copia o con datos simulados un reinicio de contador, una interrupción de adquisición y una alarma sin restablecer.
- [ ] Verificar que la identidad del agente solo lee los datos publicados. Demostrar dos consultas con cobertura y periodo explícitos, por ejemplo «¿Cuántas piezas se contaron por color?» y «¿Qué alarmas se repitieron y cuánto duraron las que se cerraron?».
