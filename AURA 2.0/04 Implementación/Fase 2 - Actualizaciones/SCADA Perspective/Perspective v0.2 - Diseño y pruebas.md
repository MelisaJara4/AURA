# Perspective v0.2 — Diseño y pruebas

**Versión:** 0.2 · 28/12/2026 · Ignition Maker 8.3.11 (b2026113016)

## Archivos

- [Paquete v0.2](AURA_PERSPECTIVE_DEV_v0.2.zip), proyecto nuevo `AURA_PERSPECTIVE_DEV_V02`.
- [Árbol editable v0.2](AURA_PERSPECTIVE_DEV_V02/).
- [Generador y verificador v0.2](tools/redesign_v02.py).
- Copia de seguridad intacta: [paquete v0.1](AURA_PERSPECTIVE_DEV_v0.1.zip) y [árbol editable v0.1](AURA_PERSPECTIVE_DEV/).
- [Tags de simulación](AURA_SIM_tags.json) y [mapa de señales](tag-mapping.csv), sin cambios. Reutiliza los recursos del banco descritos en las [instrucciones v0.1](Instrucciones%20de%20importaci%C3%B3n%20y%20pruebas.md).

## Cambios

| Vista | Actualización |
| --- | --- |
| Principal | Paleta neutra, tarjetas de los tres contadores, alarmas destacadas, esquema editable de las dos bandas y el robot, estados y solicitudes de mando diferenciados. |
| Producción | Tarjetas de contadores y gráfico histórico existente. |
| Alarmas | Indicadores de estado actual separados del diario histórico. |
| Diagnóstico | Nueva página con los 103 tags del banco agrupados por subsistema y texto de calidad. |
| Usuarios | Filtros de auditoría y consulta de banco conservados; estilo unificado. |
| Documentación | Información del proyecto en tarjeta. |
| Equipos | Cuatro vistas editables con jerarquía, señales diferenciadas y aviso de bloqueo de mandos; siete instancias de válvula y tres de motores/robot. |
| Navegación | Identidad AURA y seis destinos comunes, con aviso persistente de simulación. |

Las posiciones del esquema son ilustrativas. Los colores de estado se basan en los valores y la calidad de la señal; la calidad de los tags de memoria no certifica una conexión al PLC ni la posición física del equipo. No se han habilitado escrituras, recetas, comandos ni conexión física. OEE, tiempos de ciclo, secuencia automática visual, inspección de cámaras, gemelo digital e InduBrainAI quedan pendientes hasta contar con datos y requisitos validados.

## Verificación

- El ZIP v0.1 conserva su SHA-256 `9a967c0f902bfe92ef70e73b32bfe4ebf11bcd96d2715d6df01a39ca12ed9331`; sus 35 archivos coinciden byte a byte con el árbol local. Las vistas de v0.1 instaladas en el banco también coinciden; los cambios detectados respecto del ZIP instalado se limitan a manifiestos y `project.json`.
- v0.2: 37 archivos, 18 manifiestos completos, seis rutas de página y diez instancias de popup; 68 referencias originales preservadas, 103/103 señales de simulación disponibles y 289 transformaciones evaluadas con diez casos cada una (incluidas mala calidad y nulos). SQL de auditoría idéntico al de v0.1. No hay eventos de escritura.
- El Gateway de pruebas responde en `http://localhost:8089` y muestra Maker 8.3.11. Se observó el proyecto v0.1 instalado y la conexión `AURA_SIM_SQLite` válida. No se ha accedido al Gateway principal 8088.
- La usuaria importó v0.2 en el Gateway 8089 con el nombre `AURA_PERSPECTIVE 2`. La [sesión importada](http://localhost:8089/data/perspective/client/AURA_PERSPECTIVE%202/) responde HTTP 200. Las vistas instaladas coinciden con el paquete; solo difieren los manifiestos y `project.json`. La versión v0.1 permanece instalada, actualmente deshabilitada, y no ha sido modificada por el asistente.

## Resultados de la primera sesión (28/12/2026)

| Prueba | Resultado observado |
| --- | --- |
| Navegación | 6/6 páginas abiertas mediante sus botones. |
| Popups | 10/10 abiertos y comprobados; todos muestran el bloqueo de los mandos. |
| Principal y Diagnóstico | Defecto visual: las tarjetas y grupos Flex se comprimen en el espacio vertical, y los indicadores horizontales tienen un ancho insuficiente. |
| Producción | El Power Chart se renderiza, pero no dispone de datos históricos; los contadores muestran «Sin comunicación». |
| Alarmas | El diario se renderiza con cero eventos. La consola registra una advertencia relacionada con el objeto de alarmas vacío. |
| Auditoría | La tabla muestra ERROR. `wrapper.log` del Gateway registra `IllegalArgumentException: Enum does not contain a value for '-5'` durante la carga de Named Queries. Se comprobó en lectura que el fichero SQLite configurado contiene las cuatro filas de prueba. |
| Tags | El proveedor estándar `AURA_SIM` existe, pero su carpeta de definiciones contiene únicamente el manifiesto vacío. No hay tags de memoria importados. Los valores nulos se muestran como «Sin comunicación», sin aparentar estados activos. |
| Documentación | Contenido legible y tarjetas correctas. |

### Corrección v0.2.1

- [Paquete v0.2.1](AURA_PERSPECTIVE_DEV_v0.2.1.zip), [árbol editable](AURA_PERSPECTIVE_DEV_V021/), [generador de correcciones](tools/repair_v021.py). Conserva v0.1 y v0.2 intactas.
- Se especifica el tamaño y comportamiento de los hijos de Flex para permitir desplazamiento de página en lugar de comprimir cada tarjeta; se corrigen las anchuras de los indicadores y la altura del esquema y contadores.
- Se adaptan los parámetros de Named Query a tipo String nativo 7, contrastado con el proyecto de ejemplo de Ignition. SQLite convierte los timestamps a enteros. Cinco pruebas con parámetros de texto/nulos verificadas correctamente.
- Se mueve el filtro de origen del diario a la propiedad `conditions` del componente según el [manual de Alarm Journal Table 8.3](https://docs.inductiveautomation.com/docs/8.3/appendix/components/perspective-components/perspective-display-palette/perspective-alarm-journal-table). Se mantienen las rutas de los tags del Power Chart, que admite su conversión al histórico una vez configurados los tags con historial según el [manual Power Chart 8.3](https://docs.inductiveautomation.com/docs/8.3/appendix/components/perspective-components/perspective-chart-palette/perspective-power-chart).
- Pruebas estáticas de v0.2.1: 37 archivos, 18 manifiestos, 289 transformaciones × 10 casos, 103 señales y diez destinos de popup. El SQL y archivos anteriores permanecen intactos. **Las correcciones todavía no están verificadas en ejecución.**

### Validación de v0.2.1 en sesión (28/12/2026)

- La usuaria importó la versión corregida como `AURA_PERSPECTIVE_DEV_V021`. [Abrir la versión corregida](http://localhost:8089/data/perspective/client/AURA_PERSPECTIVE_DEV_V021/). La URL de la versión antigua `AURA_PERSPECTIVE%202` sigue mostrando los defectos originales.
- Se abrieron las seis páginas y los diez popups en la versión corregida. Los contadores, estados, diagnóstico y esquema se renderizan con dimensiones legibles; el contenido se desplaza verticalmente a nivel de página. El popup del robot dispone de desplazamiento propio. No se verificó un viewport móvil.
- La tabla de auditoría muestra las cuatro filas de SQLite sin error. Alarmas y producción se renderizan, pero todavía no tienen eventos ni muestras de banco porque los tags de memoria no están importados.
- Se solicitó autorización para importar los 103 tags exclusivamente mediante Designer del banco 8089.

### Prerrequisitos pendientes para repetir las pruebas

Importar v0.2.1 como proyecto nuevo `AURA_PERSPECTIVE_DEV_V021` en 8089. En Designer del mismo Gateway, importar [AURA_SIM_tags.json](AURA_SIM_tags.json) en la raíz del proveedor vacío `[AURA_SIM]`. No importar en 8088. El acceso a ficheros locales del navegador bloqueó la subida automática; se solicitó a la usuaria esos dos pasos.

## Pruebas a completar exclusivamente en el puerto 8089

1. Importar `AURA_PERSPECTIVE_DEV_v0.2.1.zip` como `AURA_PERSPECTIVE_DEV_V021`, dejando *Allow Overwrite* desmarcado. Importar los tags en el proveedor de banco vacío. No restaurar ningún respaldo.
2. Abrir [sesión v0.2.1 de banco](http://localhost:8089/data/perspective/client/AURA_PERSPECTIVE_DEV_V021/) y comprobar el renderizado de las seis páginas a tamaño normal y reducido.
3. Abrir cada uno de los diez popups y verificar las señales correspondientes. Confirmar que no existen mandos efectivos.
4. Verificar los tres contadores y sus tendencias, los dos indicadores de alarma y el diario de alarmas, el filtro de auditoría y el acceso a los grupos de diagnóstico. Si se necesitan cambios de valores, usar únicamente los tags de memoria de `[AURA_SIM]` del Gateway de prueba y restaurar sus valores iniciales.
5. Revisar la presentación, el desbordamiento de texto, la navegación y los registros de errores. Si aparecen errores, corregir el generador y repetir la importación solo de v0.2. Conservar v0.1 como alternativa.

Para regenerar localmente, desde esta carpeta: `python -B -X utf8 tools/redesign_v02.py`.

## Nuevo Gateway AURA (puerto 8090)

La usuaria designó el puerto 8090 para AURA. Se comprobó que contiene `AURA_V00` y `AURA_V021`. Se creó el proveedor estándar local `AURA_SIM` desde el Gateway 8090, sin modificar los proveedores `default` y `System`. La importación de los 103 tags sigue pendiente: la aprobación de acceso a Designer caducó. Los recursos de histórico, diario y SQLite de 8090 aún no existen. Abrir la [sesión corregida en 8090](http://localhost:8090/data/perspective/client/AURA_V021/). No se intervino en 8088 ni 8089.

## v0.2.2 - Vista de proceso según P&ID (29-12-2026)

- [Proyecto v0.2.2](AURA_PERSPECTIVE_DEV_v0.2.2.zip), [árbol editable](AURA_PERSPECTIVE_DEV_V022/) y [generador](tools/layout_pid_v022.py). Conserva v0.2.1 sin modificaciones.
- Fuente: [Plano_Diagrama_P&ID_Fanuc_Sicma21 - Andrés Villegas.pdf](../../../../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Plano_Diagrama_P%26ID_Fanuc_Sicma21%20-%20Andr%C3%A9s%20Villegas.pdf), página 1, revisión 1 (5/25). B1 vertical, B2 horizontal separada en el extremo superior, M-001 abajo, M-002 a la derecha, CV/CY 1–4 a la izquierda de B1, CV/CY 5–7 sobre B2, TK-001 y TK-002 entre sus actuadores y B1, robot bajo B2 a la derecha de B1.
- Se representan las relaciones neumáticas simplificadas, no el trazado exacto de tubos ni las medidas. Los 28 indicadores XH/XL, LS y ZS leen tags de simulación y distinguen calidad no válida. Las cámaras y el sensor de color son símbolos estáticos; CI-03 en el plano no se vincula a `B2_CI_04` sin confirmar equivalencia.
- [Previsualización gráfica estática](Vista%20de%20proceso%20v0.2.2%20-%20previsualizaci%C3%B3n.png), generada desde las coordenadas nativas; no es una captura de Ignition.
- Verificación estática: 37 archivos, 18 manifiestos, seis páginas, diez popups, 103 referencias de simulación, 317 transformaciones y 148 componentes del esquema. Solo cambian la vista principal y los metadatos de proyecto. Sin acciones de escritura de tags ni cambios de PLC.
- La importación de tags en 8090 se completó el 29-12-2026: 103/103 presentes, calidad buena y valores iniciales coincidentes. Queda pendiente instalar v0.2.2 como proyecto separado en 8090 y revisar el renderizado y los popups antes de sustituir la vista de `AURA_V021`.