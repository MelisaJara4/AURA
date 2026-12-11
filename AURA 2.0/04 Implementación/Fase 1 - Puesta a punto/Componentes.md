# Inventario de componentes CAD de AURA 2.0

**Fase 1 — Puesta a punto**  
**Fecha de revisión documental** 10 de diciembre de 2026

El inventario recoge el ensamblaje principal, los subensamblajes y las piezas del paquete Pack and Go de SOLIDWORKS. La hoja `Sheet1` de [BOM 1.xls](../../06%20Entregables/CAD/SW%20PKNGO/BOM%201.xls) identifica cada partida y la ruta del modelo correspondiente. El registro sigue la estructura de carpetas del paquete desplegado.

## Resumen del inventario

La BOM contiene **193 partidas** vinculadas a **137 modelos únicos**. El paquete contiene **141 archivos CAD** (35 ensamblajes `.SLDASM` y 106 piezas `.SLDPRT`). Cuatro archivos se registran en la raíz y carecen de partida en la BOM.

| Carpeta | Ensamblajes | Piezas | Archivos con partida | Archivos sin partida | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| `01-Robot` | 2 | 25 | 27 | 0 | 27 |
| `02-BANDA 1` | 18 | 30 | 48 | 0 | 48 |
| `03-BANDA 2` | 10 | 17 | 27 | 0 | 27 |
| `04-EXTRAS` | 0 | 8 | 8 | 0 | 8 |
| `05-Shared` | 2 | 25 | 27 | 0 | 27 |
| Raíz del paquete | 3 | 1 | 0 | 4 | 4 |
| **Total** | **35** | **106** | **137** | **4** | **141** |

Cada archivo se registra una sola vez. Para las piezas reutilizadas se indican todos sus ítems. Las cantidades junto a cada ítem proceden de `QTY.` y se leen en el contexto de su ensamblaje padre. Los archivos temporales de bloqueo de SOLIDWORKS quedan fuera del inventario.

## Verificación y observaciones

- El 10 de diciembre de 2026, SOLIDWORKS abrió el ensamblaje principal del paquete desplegado con cero errores y avisos. Se resolvieron 267 ocurrencias de componentes correspondientes a 138 modelos referenciados.
- El paquete mantiene los nombres de archivo de los 25 componentes de catálogo identificados durante la organización. La BOM actual contiene los identificadores y las cantidades, y carece de una columna de clasificación de compra.
- Los ítems `1.5` y `1.12` corresponden a dos archivos distintos del nivel 4. La función del segundo archivo queda pendiente de confirmación. El ítem `1.10` figura como nivel 9 en SOLIDWORKS y como nivel 8 en la documentación previa.
- Queda pendiente comprobar la posición del panel de acero del ítem `2.3`, el modelo de sensor instalado de los ítems `8.2` y `13.5`, y la designación del cilindro de los ítems `5.3` y `21.1` (`DSNU` en SOLIDWORKS y `DSNUL` en la referencia de Inventor).
- Los archivos `Prueba.SLDPRT`, `Prueba_1.SLDPRT` y las piezas auxiliares señaladas en la columna `Observaciones para revisión` requieren identificación funcional antes de cambiar su denominación.

## Registro de archivos CAD

### Raíz del paquete

| Archivo | Registro |
| --- | --- |
| [Ensamble_Principal.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/Ensamble_Principal.SLDASM) | Ensamblaje principal verificado |
| [Ensamble_Principal(2).SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/Ensamble_Principal%282%29.SLDASM) | Ensamblaje alternativo |
| [Ensamblaje robot.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/Ensamblaje%20robot.SLDASM) | Ensamblaje auxiliar del robot |
| [plataforma_placa.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/plataforma_placa.SLDPRT) | Pieza referenciada desde el ensamblaje principal |

### 01-Robot · Robot y armario

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [ROB-ArmAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-ArmAssy.SLDASM) | `1` × 1 |
| [ROB-Base.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Base.SLDPRT) | `1.1` × 1 |
| [ROB-Lvl2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl2.SLDPRT) | `1.2` × 1 |
| [ROB-Lvl3.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl3.SLDPRT) | `1.3` × 1 |
| [ROB-Lvl3Motor.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl3Motor.SLDPRT) | `1.4` × 2 |
| [ROB-Lvl4.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl4.SLDPRT) | `1.5` × 1 |
| [ROB-Lvl5.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl5.SLDPRT) | `1.6` × 1 |
| [ROB-Lvl6.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl6.SLDPRT) | `1.7` × 1 |
| [ROB-Lvl7.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl7.SLDPRT) | `1.8` × 1 |
| [ROB-Lvl7Motor.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl7Motor.SLDPRT) | `1.9` × 2 |
| [ROB-Lvl9.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-Lvl9.SLDPRT) | `1.10` × 1 |
| [ROB-FinalLvlMotor.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/ROB-FinalLvlMotor.SLDPRT) | `1.11` × 1 |
| [4to nivel robot_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/4to%20nivel%20robot_1.SLDPRT) | `1.12` × 1 |
| [CAB-Assy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-Assy.SLDASM) | `2` × 1 |
| [CAB-RobotPlate.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-RobotPlate.SLDPRT) | `2.1` × 1 |
| [CAB-AlumFrame.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-AlumFrame.SLDPRT) | `2.2` × 1 |
| [CAB-SteelPanel.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-SteelPanel.SLDPRT) | `2.3` × 1 |
| [CAB-BottomPlate.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-BottomPlate.SLDPRT) | `2.4` × 1 |
| [CAB-ControlPanel.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-ControlPanel.SLDPRT) | `2.5` × 1 |
| [CAB-OppositeControlPanel.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-OppositeControlPanel.SLDPRT) | `2.6` × 1 |
| [CAB-LvlFoot.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-LvlFoot.SLDPRT) | `2.7` × 4 |
| [CAB-Door.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-Door.SLDPRT) | `2.8` × 2 |
| [CAB-HingeLeaf1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-HingeLeaf1.SLDPRT) | `2.9` × 4 |
| [CAB-HingePin.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-HingePin.SLDPRT) | `2.10` × 4 |
| [CAB-HingeLeaf2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-HingeLeaf2.SLDPRT) | `2.11` × 4 |
| [CAB-PlateBrace.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-PlateBrace.SLDPRT) | `2.12` × 1 |
| [CAB-ElectricalPlate.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/01-Robot/CAB-ElectricalPlate.SLDPRT) | `2.13` × 1 |

### 02-BANDA 1 · Transportador 1

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C1-BeltAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-BeltAssy.SLDASM) | `14` × 1 |
| [C1-BeltModel.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-BeltModel.SLDPRT) | `14.1` × 1 |
| [S65V_colorsensors_IGES.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/S65V_colorsensors_IGES.SLDPRT) | `15` × 1 |
| [C1-CamBkt-N2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-CamBkt-N2.SLDPRT) | `16` × 1 |
| [C1-CamBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-CamBkt.SLDPRT) | `17` × 1 |
| [C1-ColorSenBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-ColorSenBkt.SLDPRT) | `18` × 1 |
| [C1-ColorSenBkt-V2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-ColorSenBkt-V2.SLDPRT) | `19` × 1 |
| [C1-Plate8mm.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/C1-Plate8mm.SLDPRT) | `20` × 2 |

#### 02.1-EST 1 · Estación 1 · Tolva, detección y empuje

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C1E1-PushAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-PushAssy.SLDASM) | `11` × 1 |
| [C1E1-PushMechAssy-V2.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-PushMechAssy-V2.SLDASM) | `11.1` × 1 |
| [C1E1-PushRod.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-PushRod.SLDPRT) | `11.1.2` × 2 |
| [163309 DNC-32-100-PPV-A---(asm_0).SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/163309%20DNC-32-100-PPV-A---%28asm_0%29.SLDASM) | `11.2` × 1 |
| [C1E1-BoxRetainer.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-BoxRetainer.SLDPRT) | `11.4` × 1 |
| [C1E1-SenAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-SenAssy.SLDASM) | `12` × 1 |
| [Pieza_Adicional_2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_2.SLDPRT) | `12.2` × 1 |
| [C1E1-HopAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-HopAssy.SLDASM) | `13` × 1 |
| [Prueba.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/Prueba.SLDPRT) | `13.1` × 1 |
| [C1E1-Hop.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-Hop.SLDASM) | `13.2` × 1 |
| [C1E1-HopPanel1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-HopPanel1.SLDPRT) | `13.2.1` × 1 |
| [Pieza_Adicional_1_2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_1_2.SLDPRT) | `13.3` × 1 |
| [Pieza_Adicional_1_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_1_1.SLDPRT) | `13.4` × 1 |
| [Pieza_Adicional_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_1.SLDPRT) | `13.6` × 1 |

#### 02.2-EST 2 · Estación 2 · Giro de la pieza

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C1E2-TurnDriveAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnDriveAssy.SLDASM) | `9` × 1 |
| [C1E2-TurnCoupling.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnCoupling.SLDPRT) | `9.1` × 1 |
| [C1E2-PartCradle.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-PartCradle.SLDPRT) | `9.2` × 1 |
| [1845713 DRVS-16-90-P--(45).SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/1845713%20DRVS-16-90-P--%2845%29.SLDASM) | `9.3` × 1 |
| [1845713 DRVS-16-90-P_gehaeuse.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/1845713%20DRVS-16-90-P_gehaeuse.SLDPRT) | `9.3.1` × 1 |
| [1845713 DRVS-16-90-P--(45)_welle.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/1845713%20DRVS-16-90-P--%2845%29_welle.SLDPRT) | `9.3.2` × 1 |
| [C1E2-TurnSenAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnSenAssy.SLDASM) | `10` × 1 |
| [C1E2-TurnBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnBkt.SLDPRT) | `10.1` × 1 |

#### 02.3-EST 3 · Estación 3 · Tolva, detección y empuje

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C1E3-PushAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-PushAssy.SLDASM) | `6` × 1 |
| [163309 DNC-32-100-PPV-A---(asm_0)_1.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/163309%20DNC-32-100-PPV-A---%28asm_0%29_1.SLDASM) | `6.1` × 1 |
| [C1E3-PushMechAssy-V2.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-PushMechAssy-V2.SLDASM) | `6.2` × 1 |
| [C1E3-PushRod.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-PushRod.SLDPRT) | `6.2.2` × 2 |
| [C1E3-ShortBoxRetainer-V2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-ShortBoxRetainer-V2.SLDPRT) | `6.3` × 1 |
| [C1E3-SenAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-SenAssy.SLDASM) | `7` × 1 |
| [Pieza_Adicional_2_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_2_1.SLDPRT) | `7.3` × 1 |
| [C1E3-HopAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-HopAssy.SLDASM) | `8` × 1 |
| [C1E3-Hop.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-Hop.SLDASM) | `8.1` × 1 |
| [C1E3-HopPanel1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-HopPanel1.SLDPRT) | `8.1.1` × 1 |
| [Prueba_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/Prueba_1.SLDPRT) | `8.3` × 1 |
| [Pieza_Adicional_3_2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_3_2.SLDPRT) | `8.4` × 1 |
| [Pieza_Adicional_3_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_3_1.SLDPRT) | `8.5` × 1 |
| [Pieza_Adicional_3.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_3.SLDPRT) | `8.6` × 1 |

#### 02.4-PUSH · Empuje y transferencia

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C1P-PushAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.4-PUSH/C1P-PushAssy.SLDASM) | `5` × 1 |
| [19250 DSNU-25-160-PPV-A---(0).SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.4-PUSH/19250%20DSNU-25-160-PPV-A---%280%29.SLDASM) | `5.3` × 1 |

#### 02.5-BARC · Lectura de códigos de barras

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [Lector codigo de barras.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.5-BARC/Lector%20codigo%20de%20barras.SLDPRT) | `3` × 1 |
| [C1BAR-ReaderBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/02-BANDA%201/02.5-BARC/C1BAR-ReaderBkt.SLDPRT) | `4` × 1 |

### 03-BANDA 2 · Transportador 2

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C2-BeltAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-BeltAssy.SLDASM) | `29` × 1 |
| [C2-LegAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-LegAssy.SLDASM) | `29.1` × 2 |
| [C2-LegFrame.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-LegFrame.SLDPRT) | `29.1.1` × 1 |
| [C2-SidePlate.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-SidePlate.SLDPRT) | `29.2` × 2 |
| [C2-SideShaft.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-SideShaft.SLDPRT) | `29.3` × 4 |
| [C2-Shaft.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-Shaft.SLDPRT) | `29.4` × 2 |
| [C2-BeltBed.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-BeltBed.SLDPRT) | `29.5` × 1 |
| [C2-Belt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-Belt.SLDPRT) | `29.6` × 1 |
| [C2-CamAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-CamAssy.SLDASM) | `30` × 1 |
| [9064-9003.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/9064-9003.SLDPRT) | `30.1` × 1 |
| [C2-CamBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/C2-CamBkt.SLDPRT) | `30.2` × 1 |

#### 03.1-EST 1 · Estación 1 · Detección y alineación

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C2E1-SenAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-SenAssy.SLDASM) | `27` × 1 |
| [Pieza_Adicional_5.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/Pieza_Adicional_5.SLDPRT) | `27.1` × 1 |
| [C2E1-AlignAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-AlignAssy.SLDASM) | `28` × 1 |
| [163309 DNC-32-100-PPV-A---(asm_0)_2.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/163309%20DNC-32-100-PPV-A---%28asm_0%29_2.SLDASM) | `28.1` × 1 |
| [C2E1-SmallCylBkt-V2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-SmallCylBkt-V2.SLDPRT) | `28.2` × 1 |
| [Pieza_Adicional_6.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/Pieza_Adicional_6.SLDPRT) | `28.3` × 1 |
| [C2E1-SmallCylBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-SmallCylBkt.SLDPRT) | `28.4` × 1 |

#### 03.2-EST 2 · Estación 2 · Estampado

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C2E2-PressurePad.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.2-EST%202/C2E2-PressurePad.SLDPRT) | `24` × 1 |
| [163309 DNC-32-100-PPV-A---(asm_0)_3.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.2-EST%202/163309%20DNC-32-100-PPV-A---%28asm_0%29_3.SLDASM) | `25` × 1 |
| [C2E2-StampBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.2-EST%202/C2E2-StampBkt.SLDPRT) | `26` × 1 |

#### 03.3-PUSH · Empuje y mesa de salida

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [C2P-PushAssy.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-PushAssy.SLDASM) | `21` × 1 |
| [19250 DSNU-25-160-PPV-A---(0)_1.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.3-PUSH/19250%20DSNU-25-160-PPV-A---%280%29_1.SLDASM) | `21.1` × 1 |
| [C2P-OutfeedTable.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-OutfeedTable.SLDASM) | `22` × 1 |
| [Mesa_Final_1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.3-PUSH/Mesa_Final_1.SLDPRT) | `22.1` × 1 |
| [C2P-TableDeck.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-TableDeck.SLDPRT) | `22.2` × 1 |
| [C2P-TableSupport.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-TableSupport.SLDPRT) | `22.3` × 1 |

### 04-EXTRAS · Elementos auxiliares

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [EXT-StorageBase.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-StorageBase.SLDPRT) | `31` × 1 |
| [EXT-RejectBin.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-RejectBin.SLDPRT) | `32` × 2 |
| [EXT-FeedTray.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-FeedTray.SLDPRT) | `33` × 1 |
| [EXT-FinishedPartsBin.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-FinishedPartsBin.SLDPRT) | `34` × 1 |
| [EXT-RoundPartBin.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-RoundPartBin.SLDPRT) | `35` × 2 |
| [EXT-SquarePartBin.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-SquarePartBin.SLDPRT) | `36` × 3 |
| [EXT-TrianglePartBin.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-TrianglePartBin.SLDPRT) | `37` × 2 |
| [EXT-Cam-V2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/04-EXTRAS/EXT-Cam-V2.SLDPRT) | `38` × 2 |

### 05-Shared · Componentes compartidos

| Archivo CAD | Ítem de la BOM y cantidad |
| --- | --- |
| [SHR-TransferPlate.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-TransferPlate.SLDPRT) | `5.1` × 1, `21.4` × 1 |
| [E3T_CD13.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/E3T_CD13.SLDASM) | `5.2` × 1, `7.1` × 2, `10.2` × 1, `12.1` × 2, `21.2` × 1, `23` × 1, `27.3` × 2 |
| [E3T_CD13_WASHER.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/E3T_CD13_WASHER.SLDPRT) | `5.2.1` × 1, `7.1.1` × 1, `10.2.1` × 1, `12.1.1` × 1, `21.2.1` × 1, `23.1` × 1, `27.3.1` × 1 |
| [E3T_CD13_BASE.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/E3T_CD13_BASE.SLDPRT) | `5.2.2` × 1, `7.1.2` × 1, `10.2.2` × 1, `12.1.2` × 1, `21.2.2` × 1, `23.2` × 1, `27.3.2` × 1 |
| [E3T_CD13_NUT.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/E3T_CD13_NUT.SLDPRT) | `5.2.3` × 2, `7.1.3` × 2, `10.2.3` × 2, `12.1.3` × 2, `21.2.3` × 2, `23.3` × 2, `27.3.3` × 2 |
| [19250 DSNU-25-160-PPV---(A----0-ZR).SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/19250%20DSNU-25-160-PPV---%28A----0-ZR%29.SLDPRT) | `5.3.1` × 1, `21.1.1` × 1 |
| [DIN-439-B - M22x1.5(F).SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/DIN-439-B%20-%20M22x1.5%28F%29.SLDPRT) | `5.3.2` × 1, `21.1.2` × 1 |
| [19250 DSNU-25-160-PPV---(A---00--0-KS).SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/19250%20DSNU-25-160-PPV---%28A---00--0-KS%29.SLDPRT) | `5.3.3` × 1, `21.1.3` × 1 |
| [DIN-439-B - M10x1.25(F).SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/DIN-439-B%20-%20M10x1.25%28F%29.SLDPRT) | `5.3.4` × 1, `6.1.3` × 1, `11.2.3` × 1, `21.1.4` × 1, `25.3` × 1, `28.1.3` × 1 |
| [SHR-MountBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-MountBkt.SLDPRT) | `5.4` × 1, `21.3` × 1 |
| [SHR-EndPlate.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-EndPlate.SLDPRT) | `5.5` × 1, `21.5` × 1 |
| [163309 DNC-32-100---(ZR).SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/163309%20DNC-32-100---%28ZR%29.SLDPRT) | `6.1.1` × 1, `11.2.1` × 1, `25.1` × 1, `28.1.1` × 1 |
| [DNC-32-100---(KS).SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/DNC-32-100---%28KS%29.SLDPRT) | `6.1.2` × 1, `11.2.2` × 1, `25.2` × 1, `28.1.2` × 1 |
| [SHR-PushHead.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-PushHead.SLDPRT) | `6.2.1` × 1, `11.1.1` × 1 |
| [SHR-CylBkt.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-CylBkt.SLDPRT) | `6.4` × 1, `11.3` × 1 |
| [SHR-SenPlate-V2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-SenPlate-V2.SLDPRT) | `7.2` × 1, `12.3` × 1, `27.2` × 1 |
| [SHR-HopPanel2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-HopPanel2.SLDPRT) | `8.1.2` × 2, `13.2.2` × 2 |
| [SHR-HopPanel3.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-HopPanel3.SLDPRT) | `8.1.3` × 2, `13.2.3` × 2 |
| [SHR-HopDivider1.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-HopDivider1.SLDPRT) | `8.1.4` × 2, `13.2.4` × 2 |
| [SHR-HopDivider2.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-HopDivider2.SLDPRT) | `8.1.5` × 1, `13.2.5` × 1 |
| [SHR-HopPanel4.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-HopPanel4.SLDPRT) | `8.1.6` × 1, `13.2.6` × 1 |
| [SHR-HopBase.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-HopBase.SLDPRT) | `8.1.7` × 1, `13.2.7` × 1 |
| [WL100-2#44##-S255037.SLDASM](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/WL100-2%2344%23%23-S255037.SLDASM) | `8.2` × 2, `13.5` × 2 |
| [Kopie von Empfaengerstrahl_3D-MARKETINGMODELL_S255037.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/Kopie%20von%20Empfaengerstrahl_3D-MARKETINGMODELL_S255037.SLDPRT) | `8.2.1` × 1, `13.5.1` × 1 |
| [Kopie von Sendestrahl_3D-MARKETINGMODELL_S255037.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/Kopie%20von%20Sendestrahl_3D-MARKETINGMODELL_S255037.SLDPRT) | `8.2.2` × 1, `13.5.2` × 1 |
| [Kopie von WL100L_Connector_3D-MARKETINGMODELL_S255037.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/Kopie%20von%20WL100L_Connector_3D-MARKETINGMODELL_S255037.SLDPRT) | `8.2.3` × 1, `13.5.3` × 1 |
| [SHR-LvlFoot.SLDPRT](../../06%20Entregables/CAD/SW%20PKNGO/05-Shared/SHR-LvlFoot.SLDPRT) | `14.2` × 4, `29.7` × 4 |
