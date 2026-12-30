# Instrucciones de importación y pruebas

**AURA_PERSPECTIVE_DEV v0.1 · Ignition Perspective 8.3.11 · Banco de simulación**

**Estado.** Generado y verificado fuera de Ignition. Por indicación de la usuaria, la importación y las pruebas de Designer y de sesión se retomarán cuando las solicite.

## Archivos

| Archivo | Uso |
| --- | --- |
| [AURA_PERSPECTIVE_DEV_v0.1.zip](AURA_PERSPECTIVE_DEV_v0.1.zip) | Importar como proyecto nuevo. Contiene cinco páginas y cuatro vistas de equipo reutilizables para diez popups. |
| [Árbol editable](AURA_PERSPECTIVE_DEV/) | Recursos nativos de Perspective, estilos, configuración de páginas y Named Query. |
| [AURA_SIM_tags.json](AURA_SIM_tags.json) | Importar los 103 tags de memoria en la raíz de `[AURA_SIM]`. |
| [tag-mapping.csv](tag-mapping.csv) | Dirección, tipo, acceso original, ruta prevista y correspondencia de cada señal. Las rutas futuras son candidatas sin NodeId confirmado. |
| [Inventario de fuentes Vision](Inventario%20de%20fuentes%20Vision.md) | Ventanas, etiquetas de origen, clases, navegación, perfiles y contraste de los archivos. |
| [Generador](tools/generate.py) y [verificador](tools/verify.py) | Regenerar y comprobar los archivos con Python 3.11 o posterior y su biblioteca estándar. |

## Preparar el banco

Usa un Gateway aislado, sin ruta a la célula, con Ignition 8.3.11, Perspective y una licencia que cubra el uso. Maker admite uso personal, educativo y no comercial. Para contrastar Vision en vivo se necesita una licencia y un módulo compatibles. [Ignition Maker Edition 8.3](https://docs.inductiveautomation.com/docs/8.3/other-editions/ignition-maker-edition).

Crea los recursos en ese banco con los nombres exactos.

| Recurso | Configuración |
| --- | --- |
| `AURA_SIM` | Proveedor de tags estándar local. En **Services → Tags**, crea un proveedor nuevo. Las pruebas de valores se hacen con una cuenta autorizada desde el Tag Browser. Mantén el proveedor fuera de la exposición OPC UA. [Tag Providers](https://docs.inductiveautomation.com/docs/8.3/platform/tags/tag-providers). |
| `AURA_SIM_Historia` | Historiador local nuevo. Los tres contadores del JSON ya apuntan a este nombre. [Core Historian](https://docs.inductiveautomation.com/docs/8.3/ignition-modules/tag-historian/tag-history-providers/internal-historian-questdb). |
| `AURA_SIM_Alarmas` | Diario interno nuevo. Filtra por fuente `prov:AURA_SIM:/tag:*` y habilita el registro de activaciones y retornos. Las dos alarmas se activan al pasar su tag a `true` y se reconocen automáticamente al despejarse. [Alarm Journal](https://docs.inductiveautomation.com/docs/8.3/platform/alarming/alarm-journal). |
| `AURA_SIM_SQLite` | Conexión SQLite local dedicada al archivo de datos ficticios. El controlador SQLite está incluido en Ignition. [Database Connections](https://docs.inductiveautomation.com/docs/8.3/platform/database-connections). |

Para crear la base de auditoría de ejemplo, ejecuta desde esta carpeta. El archivo debe ser nuevo y estar en una carpeta a la que tenga acceso la cuenta de servicio del Gateway de banco.

~~~powershell
python -X utf8 .\tools\generate.py --audit-db 'C:\ruta\de\banco\AURA_SIM_Auditoria.db'
~~~

Configura **Connections → Databases** con el tipo SQLite y la URL `jdbc:sqlite:C:/ruta/de/banco/AURA_SIM_Auditoria.db`. La consulta `getAuditEvents` solo ejecuta un `SELECT` sobre esa conexión. El SQL de producción permanece como referencia en el [ZIP Vision original](../../../../AURA%201.0/Software%20de%20la%20celda/SCADA%20Ignition/Proyecto%20Vision/SCADA_CELULA_FANUC_2026-12-16_1241.zip), bajo `ignition/named-query/getAuditEvents/query.sql`. La adaptación [getAuditEvents.sim.sql](tools/getAuditEvents.sim.sql) usa parámetros y UTC.

## Importar y abrir el proyecto

1. En el Gateway de banco, abre **Platform → System → Projects → Import Project**, elige [AURA_PERSPECTIVE_DEV_v0.1.zip](AURA_PERSPECTIVE_DEV_v0.1.zip) e introduce `AURA_PERSPECTIVE_DEV` como nombre de un proyecto nuevo. Si el nombre ya existe, revisa qué contiene antes de continuar. [Project Export and Import](https://docs.inductiveautomation.com/docs/8.3/platform/projects/project-export-and-import).
2. Abre ese proyecto en Designer. En el Tag Browser, selecciona la raíz de `[AURA_SIM]` e importa [AURA_SIM_tags.json](AURA_SIM_tags.json) con **Import Tags → Direct → Abort** para detectar colisiones. Comprueba 103 tags, todos de memoria. [Exporting and Importing Tags](https://docs.inductiveautomation.com/docs/8.3/platform/tags/exporting-and-importing-tags).
3. Abre el proyecto en una sesión Perspective desde el Gateway de banco. Revisa las vistas y registra el resultado observado en cada prueba.

## Pruebas pendientes en el Gateway

| Prueba | Criterio |
| --- | --- |
| Importación y edición | El Gateway crea el proyecto y Designer abre las once vistas. Guarda y exporta desde el Gateway de banco después de comprobar el resultado. |
| Navegación | Abren Principal, Usuarios, Alarmas, Tags e Información. En Principal, abre y cierra Robot FANUC, Motor 1, Motor 2 y CV_1 a CV_7. Las siete válvulas deben cargar instancias distintas de la misma vista. |
| Válvulas y equipos | En Tag Browser, cambia `B1_XH_01` a `true` y verifica que CV_1 lo refleja y CV_2 conserva su valor. Repite con `B2_XL_07` en CV_7. Cambia las señales de listo, ocupado y terminado de un trabajo del robot. Los campos de solicitud solo muestran el valor del tag. |
| Contadores e histórico | Cambia los tags `STAT_BLUE_CNT`, `STAT_RED_CNT` y `STAT_GREEN_CNT` de cero a 12, 4 y 7. El sinóptico debe mostrar esos valores. Haz otra variación y revisa las muestras de las tres series en el rango del Power Chart. Prueba `0` y `65535` como extremos del Word simulado mediante `Int4`. |
| Alarmas | Cambia `SCD_EST_ALM` y `SCD_EST_FAULT` a `true` y luego a `false`. Verifica los indicadores y el ciclo en el diario. |
| Auditoría | Deben aparecer cuatro filas ficticias del 24/12/2026, 10:00–10:07 UTC. `sim_operador` devuelve tres filas y `sim_mantenimiento` una. En hora de Madrid, 11:02–11:04 inclusive devuelve dos filas con Todos. Un intervalo invertido devuelve cero. |
| Pérdida de calidad | Deshabilita temporalmente el proveedor de banco y verifica el mensaje «Sin comunicación» o la indicación de mala calidad de Perspective. Vuelve a habilitar el proveedor y comprueba la recuperación. |
| Visualización y aislamiento | Revisa escritorio y tablet. Comprueba las cinco páginas y diez popups, las opciones del gráfico y los logs de sesión. Confirma la ausencia de acciones de escritura de la interfaz y de rutas al equipo real. |

Sin los recursos de banco, las consultas pueden mostrar vacío o un error de calidad. La gráfica y el diario necesitan muestras y transiciones registradas después de su configuración.

## Verificación realizada

- 35 archivos en el ZIP, idénticos al árbol extraído. Se analizaron 34 JSON de proyecto y 17 manifiestos de recursos. El ZIP Vision sirvió para contrastar la disposición raíz del archivo y `samplequickstart`, instalado con Ignition 8.3.11, para cotejar los tipos de componentes y la estructura de recursos.
- 103/103 señales CJ1M y 68/68 referencias Vision con destino de lectura en Perspective. Los 35 tags restantes están en el inventario de simulación. Se verificaron 100 Boolean, 3 Int4, 3 configuraciones de historial y 2 definiciones de alarma.
- Cinco rutas de página y diez instancias de popup sin destinos pendientes en el árbol. Se probaron 69 transformaciones de texto fuera de Ignition con valores representativos y calidad buena, mala y nula.
- Diez casos SQLite aprobados con datos ficticios. Se comprobaron filtros, límites inclusivos, orden descendente y máximo de 500 filas.
- Los 15 binarios y sus miniaturas coinciden entre el ZIP Vision y el respaldo. Cuatro archivos de proyecto difieren. [Contraste de fuentes](Inventario%20de%20fuentes%20Vision.md).

Los manifiestos incluyen el contenido de cada recurso. Ignition registra la firma de modificación al procesarlo. La aceptación nativa de los recursos, el renderizado, los bindings y la captura de eventos quedan sujetos a la importación de banco. [resource.json en Ignition 8.3](https://docs.inductiveautomation.com/docs/8.3/appendix/reference-pages/resource-json-file).

## Regenerar el ZIP y verificar

El generador lee las fuentes Vision, CJ1M y FUXA del vault. El respaldo es opcional para regenerar el proyecto y necesario para repetir el contraste completo. Cuando se indica, su tamaño y SHA-256 se verifican antes de leerlo. El verificador usa la muestra local de Ignition indicada en el encargo. Para una instalación distinta, pasa su carpeta `samplequickstart` con `--sample`.

~~~powershell
python -B -X utf8 .\tools\generate.py --backup 'C:\ruta\al\respaldo.gwbk'
python -B -X utf8 .\tools\verify.py
~~~

El verificador usa aserciones. Ejecútalo con el intérprete estándar. Las ediciones realizadas en Designer se guardan en la exportación del banco. Para repetirlas a partir de las fuentes, traslada los cambios correspondientes al generador.

## Restauración y alcance

En el banco, deshabilita primero `AURA_PERSPECTIVE_DEV` y cierra sus sesiones para volver al estado anterior a la prueba. Conserva una exportación de las pruebas si hace falta revisarlas. Retira los cuatro recursos de simulación solo del Gateway de banco y después de confirmar que no tienen otros consumidores.

La versión v0.1 incluye supervisión y datos ficticios. Siguen pendientes la recuperación de los datos originales, imágenes corporativas, roles, NodeId, la confirmación de las condiciones de mando y la paridad en ejecución con Vision. Los mandos de equipo, la puesta en servicio y el SAT quedan fuera de esta entrega.

