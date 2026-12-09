# Inventario de componentes CAD de AURA 2.0

**Fase 1 — Puesta a punto**  
**Fecha de revisión documental** 26 de noviembre de 2026

El inventario recoge los modelos de pieza y ensamblaje del paquete Pack and Go de la célula. La fuente es la hoja `BOM` de [`BOM.xlsx`](../../06%20Entregables/CAD/AURA%202.0/BOM.xlsx). La estructura de carpetas corresponde al [proyecto Inventor `ASSY 2.0.ipj`](../../06%20Entregables/CAD/AURA%202.0/ASSY%202.0.ipj).

## Resumen del inventario

La [BOM](C:\Users\mjaramillo\Documents\Melisa\AURA\AURA 2.0\06 Entregables\CAD\AURA 2.0\BOM.xlsx) contiene **129 partidas**, de las cuales **84** tienen estructura `Normal` y **45** tienen estructura `Purchased`. El espacio de trabajo contiene **109 archivos CAD** (85 piezas `.ipt` y 24 ensamblajes `.iam`). De ellos, **103** figuran en la BOM y **6** carecen de partida propia.

| Grupo de archivos | Normal | Purchased | Sin partida | Total |
| --- | ---: | ---: | ---: | ---: |
| Robot y alimentación inicial | 28 | 0 | 1 | 29 |
| Transportador 1 | 26 | 7 | 0 | 33 |
| Transportador 2 | 23 | 1 | 4 | 28 |
| Componentes compartidos | 6 | 12 | 0 | 18 |
| Ensamblaje principal | 0 | 0 | 1 | 1 |
| **Total** | **83** | **20** | **6** | **109** |

Cada archivo se cuenta una sola vez. Un archivo puede aparecer en varios ítems cuando se reutiliza. Las cantidades de la columna `QTY` se interpretan dentro del ensamblaje padre de cada partida.

## Distribución por estación

| Grupo | Función y elementos principales | Ítems de la BOM |
| --- | --- | --- |
| Robot | Armario, unidad FANUC M-6iB y bandeja de alimentación | `1`, `2`, `16` |
| Transportador 1 | Transporte y nivelación | `3` |
| Estaciones 1 y 3 | Subensamblajes compartidos de tolva, detección y empuje para perforación | `5`, `6`, `7` |
| Estación 2 | Giro de la pieza | `9` |
| Estaciones 2 y 4 | Soporte de cámara compartido | `8` |
| Estaciones 4 y 7 | Subensamblaje de empuje compartido | `10` |
| Transportador 2 | Transporte y nivelación | `4` |
| Estación 5 | Detección y alineación | `11`, `12` |
| Estación 6 | Estampado | `13` |
| Estación 7 | Cámara y mesa de salida | `14`, `15` |

## Observaciones de revisión

- El ítem `2.1` agrupa el modelo de nivel 4 y el suplemento del rotor. Los dos archivos se enlazan de forma individual.
- La posición del panel del ítem `1.4` se debe confirmar. La BOM lo describe como trasero y el modelo CAD como lateral. Para el ítem `2.8`, la BOM indica nivel 9 y el modelo CAD indica nivel 8.
- Queda pendiente confirmar el modelo instalado del sensor del ítem `5.4` y la designación del cilindro del ítem `10.1`. La BOM identifica el cilindro como `DSNU` y el archivo CAD como `DSNUL`.
- Queda pendiente confirmar la función de los componentes de los ítems `5.2`, `5.3`, `6.3`, `11.3` y `12.4`. El modelo derivado de las patas del transportador 2 y la base de la bandeja de alimentación se incluyen en el registro de archivos.

## Registro de archivos CAD

### Ensamblaje principal

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [ASSY 2.0.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/ASSY%202.0.iam) | — | Sin partida |

### 01 · Robot y alimentación inicial

#### Bandeja de alimentación

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [16-ROB_FeedTray.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/01-Feed%20Tray/16-ROB_FeedTray.ipt) | `16` | Normal |
| [Caja_Piezas_Base.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/01-Feed%20Tray/Caja_Piezas_Base.ipt) | — | Sin partida |

#### Armario

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [1-CAB_Assy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1-CAB_Assy.iam) | `1` | Normal |
| [1.1-CAB_RobotPlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.1-CAB_RobotPlate.ipt) | `1.1` | Normal |
| [1.2-CAB_AlumFrame.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.2-CAB_AlumFrame.ipt) | `1.2` | Normal |
| [1.3-CAB_BottomPlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.3-CAB_BottomPlate.ipt) | `1.3` | Normal |
| [1.4-CAB_LatPanel.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.4-CAB_LatPanel.ipt) | `1.4` | Normal |
| [1.5-CAB_ControlPanel.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.5-CAB_ControlPanel.ipt) | `1.5` | Normal |
| [1.6-CAB_RearPanel.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.6-CAB_RearPanel.ipt) | `1.6` | Normal |
| [1.7-CAB_LvlFoot.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.7-CAB_LvlFoot.ipt) | `1.7` | Normal |
| [1.8-CAB_Door.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.8-CAB_Door.ipt) | `1.8` | Normal |
| [1.9-CAB_HingeLeaf1.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.9-CAB_HingeLeaf1.ipt) | `1.9` | Normal |
| [1.10-CAB_HingePin.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.10-CAB_HingePin.ipt) | `1.10` | Normal |
| [1.11-CAB_HingeLeaf2.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.11-CAB_HingeLeaf2.ipt) | `1.11` | Normal |
| [1.12-CAB_PlateBrace.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.12-CAB_PlateBrace.ipt) | `1.12` | Normal |
| [1.13-CAB_ElectricalPlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/02-Cabinet/1.13-CAB_ElectricalPlate.ipt) | `1.13` | Normal |

#### Robot FANUC

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [2-ROB_M-6iB.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2-ROB_M-6iB.iam) | `2` | Normal |
| [2.1-ROB_RotorAddon.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.1-ROB_RotorAddon.ipt) | `2.1` | Normal |
| [Nivel4_Robot_Fanuc.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/Nivel4_Robot_Fanuc.ipt) | `2.1` | Normal |
| [2.2-ROB_Base.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.2-ROB_Base.ipt) | `2.2` | Normal |
| [2.3-ROB_Lvl2.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.3-ROB_Lvl2.ipt) | `2.3` | Normal |
| [2.4-ROB_Lvl3.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.4-ROB_Lvl3.ipt) | `2.4` | Normal |
| [2.5-ROB_Lvl5.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.5-ROB_Lvl5.ipt) | `2.5` | Normal |
| [2.6-ROB_Lvl6.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.6-ROB_Lvl6.ipt) | `2.6` | Normal |
| [2.7-ROB_Lvl7.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.7-ROB_Lvl7.ipt) | `2.7` | Normal |
| [2.8-ROB_Lvl8.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.8-ROB_Lvl8.ipt) | `2.8` | Normal |
| [2.9-ROB_Lvl3Motor.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.9-ROB_Lvl3Motor.ipt) | `2.9` | Normal |
| [2.10-ROB_Lvl7Motor.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.10-ROB_Lvl7Motor.ipt) | `2.10` | Normal |
| [2.11-ROB_Lvl8Motor.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/01-Robot/03-Arm/2.11-ROB_Lvl8Motor.ipt) | `2.11` | Normal |

### 02 · Transportador 1

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [3-CV1_Assy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/3-CV1_Assy.iam) | `3` | Normal |
| [3.1-CV1_BeltModel.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/3.1-CV1_BeltModel.ipt) | `3.1` | Normal |
| [3.3-CV1_FootMir.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/3.3-CV1_FootMir.ipt) | `3.3` | Normal |

#### Estaciones 1 y 3 · Perforación

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [5-S1S3_HopAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/5-S1S3_HopAssy.iam) | `5` | Normal |

#### Estaciones 1 y 3 · Tolva

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [5.1-S1S3_Hop.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1-S1S3_Hop.iam) | `5.1` | Normal |
| [5.1.1-S1S3_HopPanel1.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.1-S1S3_HopPanel1.ipt) | `5.1.1` | Normal |
| [5.1.2-S1S3_HopPanel2.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.2-S1S3_HopPanel2.ipt) | `5.1.2` | Normal |
| [5.1.3-S1S3_HopPanel3.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.3-S1S3_HopPanel3.ipt) | `5.1.3` | Normal |
| [5.1.4-S1S3_HopDivider1.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.4-S1S3_HopDivider1.ipt) | `5.1.4` | Normal |
| [5.1.5-S1S3_HopDivider2.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.5-S1S3_HopDivider2.ipt) | `5.1.5` | Normal |
| [5.1.6-S1S3_HopPanel4.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.6-S1S3_HopPanel4.ipt) | `5.1.6` | Normal |
| [5.1.7-S1S3_HopBase.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.1.7-S1S3_HopBase.ipt) | `5.1.7` | Normal |
| [5.2-S1S3_HopBlock.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.2-S1S3_HopBlock.ipt) | `5.2` | Normal |
| [5.3-S1S3_HopBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/5.3-S1S3_HopBracket.ipt) | `5.3` | Normal |
| [WL100-2#44##-S255037.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/WL100-2%2344%23%23-S255037.iam) | `5.4` | Purchased |
| [Kopie von Empfaengerstrah.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/Kopie%20von%20Empfaengerstrah.ipt) | `5.4.1` | Purchased |
| [Kopie von Sendestrahl^3D-.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/Kopie%20von%20Sendestrahl%5E3D-.ipt) | `5.4.2` | Purchased |
| [Kopie von WL100L_Connecto.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/01-Hopper/Kopie%20von%20WL100L_Connecto.ipt) | `5.4.3` | Purchased |

#### Estaciones 1 y 3 · Sensores

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [6-S1S3_SenAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/02-Sensors/6-S1S3_SenAssy.iam) | `6` | Normal |
| [6.3-S1S3_SenBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/02-Sensors/6.3-S1S3_SenBracket.ipt) | `6.3` | Normal |

#### Estaciones 1 y 3 · Empujador

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [7-S1S3_PusherAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/03-Pusher/7-S1S3_PusherAssy.iam) | `7` | Normal |
| [7.1-S1S3_CylBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/03-Pusher/7.1-S1S3_CylBracket.ipt) | `7.1` | Normal |
| [7.3-S1S3_BoxRetainer.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/03-Pusher/7.3-S1S3_BoxRetainer.ipt) | `7.3` | Normal |
| [7.4-S1S3_Pusher.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/03-Pusher/7.4-S1S3_Pusher.iam) | `7.4` | Normal |
| [7.4.1-S1S3_PusherHead.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/03-Pusher/7.4.1-S1S3_PusherHead.ipt) | `7.4.1` | Normal |
| [7.4.2-S1S3_PusherRod.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/01-Stations%201%20and%203%20-%20drilling/03-Pusher/7.4.2-S1S3_PusherRod.ipt) | `7.4.2` | Normal |

#### Estación 2 · Giro

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [9-S2_TurnAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/02-Station%202%20-%20turning/9-S2_TurnAssy.iam) | `9` | Normal |
| [9.1-S2_TurnBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/02-Station%202%20-%20turning/9.1-S2_TurnBracket.ipt) | `9.1` | Normal |
| [1845713 DRVS-16-90-P--(45).iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/02-Station%202%20-%20turning/1845713%20DRVS-16-90-P--%2845%29.iam) | `9.3` | Purchased |
| [1845713 DRVS-16-90-P_gehaeuse.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/02-Station%202%20-%20turning/1845713%20DRVS-16-90-P_gehaeuse.ipt) | `9.3.1` | Purchased |
| [1845713 DRVS-16-90-P--(45)_welle.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/02-Station%202%20-%20turning/1845713%20DRVS-16-90-P--%2845%29_welle.ipt) | `9.3.2` | Purchased |
| [9.4-S2_PartCradle.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/02-Station%202%20-%20turning/9.4-S2_PartCradle.ipt) | `9.4` | Normal |

#### Estaciones 2 y 4 · Soporte de cámara

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [8-S2S4_CameraBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/02-Conveyor_1/04-Stations%202%20and%204%20-%20camera%20mount/8-S2S4_CameraBracket.ipt) | `8` | Normal |

### 03 · Transportador 2

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [4-CV2_Assy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/4-CV2_Assy.iam) | `4` | Normal |
| [Pata_Bases_SICMA21_MIR1.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/Pata_Bases_SICMA21_MIR1.ipt) | — | Sin partida |
| [Pata_Bases_SICMA21_MIR1_MIR.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/Pata_Bases_SICMA21_MIR1_MIR.ipt) | — | Sin partida |
| [Pata_Bases_SICMA21_MIR2.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/Pata_Bases_SICMA21_MIR2.ipt) | — | Sin partida |

#### Banda

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [4.1-CV2_BeltAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1-CV2_BeltAssy.iam) | `4.1` | Normal |
| [4.1.1-CV2_SidePlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.1-CV2_SidePlate.ipt) | `4.1.1` | Normal |
| [4.1.2-CV2_SideShaft.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.2-CV2_SideShaft.ipt) | `4.1.2` | Normal |
| [4.1.3-CV2_Shaft.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.3-CV2_Shaft.ipt) | `4.1.3` | Normal |
| [4.1.4-CV2_BeltBed.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.4-CV2_BeltBed.ipt) | `4.1.4` | Normal |
| [4.1.5-CV2_Belt.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.5-CV2_Belt.ipt) | `4.1.5` | Normal |
| [4.1.6-CV2_LegAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.6-CV2_LegAssy.iam) | `4.1.6` | Normal |
| [4.1.6.1-CV2_LegFrame.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/4.1.6.1-CV2_LegFrame.ipt) | `4.1.6.1` | Normal |
| [Banda2_SICMA21_Version2.0.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/01-Belt/Banda2_SICMA21_Version2.0.ipt) | — | Sin partida |

#### Estación 5 · Alineación

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [11-S5_SenAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/05-Station%205%20-%20aligner/11-S5_SenAssy.iam) | `11` | Normal |
| [11.3-S5_SenBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/05-Station%205%20-%20aligner/11.3-S5_SenBracket.ipt) | `11.3` | Normal |
| [12-S5_AlignAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/05-Station%205%20-%20aligner/12-S5_AlignAssy.iam) | `12` | Normal |
| [12.2-S5_SmallCylBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/05-Station%205%20-%20aligner/12.2-S5_SmallCylBracket.ipt) | `12.2` | Normal |
| [12.3-S5_SmallCylBracketV2.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/05-Station%205%20-%20aligner/12.3-S5_SmallCylBracketV2.ipt) | `12.3` | Normal |
| [12.4-S5_AlignBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/05-Station%205%20-%20aligner/12.4-S5_AlignBracket.ipt) | `12.4` | Normal |

#### Estación 6 · Estampado

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [13-S6_StampAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/06-Station%206%20-%20stamper/13-S6_StampAssy.iam) | `13` | Normal |
| [13.1-S6_StampBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/06-Station%206%20-%20stamper/13.1-S6_StampBracket.ipt) | `13.1` | Normal |
| [13.3-S6_PressurePad.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/06-Station%206%20-%20stamper/13.3-S6_PressurePad.ipt) | `13.3` | Normal |

#### Estación 7 · Cámara

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [14-S7_CameraAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/07-Station%207%20-%20pusher2/01-Camera/14-S7_CameraAssy.iam) | `14` | Normal |
| [14.1-S7_CameraBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/07-Station%207%20-%20pusher2/01-Camera/14.1-S7_CameraBracket.ipt) | `14.1` | Normal |
| [9064-9003.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/07-Station%207%20-%20pusher2/01-Camera/9064-9003.ipt) | `14.2` | Purchased |

#### Estación 7 · Mesa de salida

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [15-S7_OutfeedTable.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/07-Station%207%20-%20pusher2/02-Outfeed/15-S7_OutfeedTable.iam) | `15` | Normal |
| [15.1-S7_TableDeck.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/07-Station%207%20-%20pusher2/02-Outfeed/15.1-S7_TableDeck.ipt) | `15.1` | Normal |
| [15.2-S7_TableSupport.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/03-Conveyor_2/07-Station%207%20-%20pusher2/02-Outfeed/15.2-S7_TableSupport.ipt) | `15.2` | Normal |

### 04 · Componentes compartidos

#### Estaciones 4 y 7 · Empujador

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [10-S4S7_PusherAssy.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/10-S4S7_PusherAssy.iam) | `10` | Normal |
| [10.2-S4S7_TransferPlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/10.2-S4S7_TransferPlate.ipt) | `10.2` | Normal |
| [10.3-S4S7_MountBracket.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/10.3-S4S7_MountBracket.ipt) | `10.3` | Normal |
| [10.5-S4S7_EndPlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/10.5-S4S7_EndPlate.ipt) | `10.5` | Normal |

#### Estaciones 4 y 7 · Cilindro

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [DSNUL-25-160-PPV-A.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/01-Cylinder/DSNUL-25-160-PPV-A.iam) | `10.1` | Purchased |
| [DIN-439-B - M22x1_5(F).ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/01-Cylinder/DIN-439-B%20-%20M22x1_5%28F%29.ipt) | `10.1.1` | Purchased |
| [DSNUL-25-160-PPV-A _ Embolo.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/01-Cylinder/DSNUL-25-160-PPV-A%20_%20Embolo.ipt) | `10.1.3` | Purchased |
| [DSNUL-25-160-PPV-A _ Bastago.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/01-Stations%204%20and%207%20-%20pusher/01-Cylinder/DSNUL-25-160-PPV-A%20_%20Bastago.ipt) | `10.1.4` | Purchased |

#### Patas de los transportadores

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [3.2-SHR_LvlFoot.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/02-Conveyor%20Feet/3.2-SHR_LvlFoot.ipt) | `3.2`, `4.2` | Normal |

#### Sensores

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [6.2-SHR_SenPlate.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/03-Sensors/6.2-SHR_SenPlate.ipt) | `6.2`, `11.2` | Normal |

#### Sensor E3T-CD13

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [E3T_CD13.iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/03-Sensors/01-E3T-CD13/E3T_CD13.iam) | `6.1`, `9.2`, `10.4`, `11.1`, `13.4` | Purchased |
| [E3T_CD13_WASHER.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/03-Sensors/01-E3T-CD13/E3T_CD13_WASHER.ipt) | `6.1.1`, `9.2.1`, `10.4.1`, `11.1.1`, `13.4.1` | Purchased |
| [E3T_CD13_BASE.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/03-Sensors/01-E3T-CD13/E3T_CD13_BASE.ipt) | `6.1.2`, `9.2.2`, `10.4.2`, `11.1.2`, `13.4.2` | Purchased |
| [E3T_CD13_NUT.ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/03-Sensors/01-E3T-CD13/E3T_CD13_NUT.ipt) | `6.1.3`, `9.2.3`, `10.4.3`, `11.1.3`, `13.4.3` | Purchased |

#### Cilindro Festo 163309

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [163309 DNC-32-100-PPV-A---(asm_0).iam](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/04-Pneumatics/01-id163309/163309%20DNC-32-100-PPV-A---%28asm_0%29.iam) | `7.2`, `12.1`, `13.2` | Purchased |
| [163309 DNC-32-100---(ZR).ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/04-Pneumatics/01-id163309/163309%20DNC-32-100---%28ZR%29.ipt) | `7.2.1`, `12.1.1`, `13.2.1` | Purchased |
| [DNC-32-100---(KS).ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/04-Pneumatics/01-id163309/DNC-32-100---%28KS%29.ipt) | `7.2.2`, `12.1.2`, `13.2.2` | Purchased |

#### Tornillería

| Archivo CAD | Ítems de la BOM | Estructura BOM |
| --- | --- | --- |
| [DIN-439-B - M10x1_25(F).ipt](../../06%20Entregables/CAD/AURA%202.0/Workspaces/Workspace/04-Shared/05-Hardware/DIN-439-B%20-%20M10x1_25%28F%29.ipt) | `7.2.3`, `10.1.2`, `12.1.3`, `13.2.3` | Purchased |
