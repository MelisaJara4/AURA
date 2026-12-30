# Migración del SCADA a FUXA

*Copia de banco · 22 de diciembre de 2026*

[Abrir el archivo de proyecto FUXA](AURA%202.0%20-%20SCADA%20FANUC.fuxap).

La copia contiene **103 tags locales** y **15 pantallas editables**. En el editor de FUXA 1.3.6, abre una instancia de pruebas vacía y usa **Abrir proyecto** para cargar el archivo `.fuxap`. La vista inicial es `0.MAIN`. Desde el sinóptico se accede al robot, los dos motores y las siete electroválvulas.

## Alcance de la copia

| Bloque | Implementación |
| --- | --- |
| Tags del CJ1M | 100 variables booleanas y 3 numéricas. Se conservan el nombre, la dirección OMRON y, en la descripción, el tipo, el permiso y el intervalo de muestreo de origen. Se cargan como variables internas en `CJ1M · Simulación local`. |
| Vista general y equipos | Sinóptico con estados, sensores y contadores. Las vistas de equipo muestran las señales de posición, habilitación, marcha y trabajos. Las órdenes que figuraban en Vision se presentan como indicadores o se identifican como pendientes de puesta en servicio. |
| Tendencias | Gráfico de `STAT_BLUE_CNT`, `STAT_RED_CNT` y `STAT_GREEN_CNT` con adquisición local por cambio y muestreo periódico. La serie se crea con las muestras de esta copia. |
| Alarmas | Tabla de alarmas activas y registro de eventos locales para `SCD_EST_ALM` y `SCD_EST_FAULT`. El reconocimiento corresponde al registro de FUXA. |
| Auditoría e información | Vista de auditoría con estado vacío hasta recuperar los registros de Ignition. Vista de información con el contexto y la autoría del proyecto original. |

[Exportación de Ignition Vision](../../../../AURA%201.0/Software%20de%20la%20celda/SCADA%20Ignition/Proyecto%20Vision/SCADA_CELULA_FANUC_2026-12-16_1241.zip) · [CJ1M.csv de KepServerEX](../../../../AURA%201.0/Software%20de%20la%20celda/OPC%20UA/CJ1M.csv)

## Verificación y puesta en servicio

Se cotejaron los 103 tags contra el CSV. Se verificaron la estructura SVG de las 15 vistas, las rutas de navegación desde la pantalla principal y los destinos de los enlaces a variables. El almacenamiento de proyectos de FUXA 1.3.6 guardó y volvió a leer la copia desde una base SQLite aislada. En el motor de FUXA se comprobaron la publicación de variables, la entrega de las muestras de los tres contadores al registro y la activación, el reconocimiento y el restablecimiento de las dos alarmas en el histórico de prueba.

- [ ] Abrir la copia en el visor de FUXA y comprobar visualmente las pantallas, la navegación y el gráfico.
- [ ] Obtener el endpoint y los `NodeId` navegando el servidor KepServerEX. El CSV contiene direcciones de memoria del PLC. Probar primero en lectura los tres contadores, las dos alarmas y los estados de posición.
- [ ] Recuperar la base SQLite del SCADA de Ignition y comprobar la cobertura del histórico de contadores, alarmas y auditoría.
- [ ] Validar en una sesión de puesta en servicio qué mandos pasan a FUXA y cómo interactúan con la lógica del PLC.
