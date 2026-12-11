# Propuesta de organización del CAD en SOLIDWORKS

**AURA 2.0 · 10 de diciembre de 2026 · Propuesta inicial archivada**

La nomenclatura y las rutas aplicadas figuran en [BOM 1.xls](SW%20PKNGO/BOM%201.xls). Los enlaces de esta propuesta apuntan a los archivos actuales.

[BOM 1.xls](SW%20PKNGO/BOM%201.xls) registra **193 partidas** con correspondencia por nombre a **137 archivos CAD únicos**. El paquete contiene **141 archivos CAD** (35 ensamblajes y 106 piezas). La correspondencia de nombres se comprobó contra los archivos de la carpeta. La asignación a estaciones sigue la documentación de AURA y queda pendiente de comprobar en el árbol de SOLIDWORKS.

## Criterios de nombre y carpeta

- Usar `Ítem-Grupo_Pieza` con los ítems de `BOM 1.xls` y nombres breves en inglés. Para un archivo reutilizado, se toma su primer ítem como identificador y se recogen los demás en la misma fila.
- Mantener los nombres de **25 archivos de catálogo identificables** por sus denominaciones comerciales. La BOM carece de una columna de compra y los componentes de procedencia incierta se indican en la tabla.
- Conservar cada variante como archivo independiente hasta comprobar su configuración y sus referencias. Mantener el ensamblaje raíz en la carpeta principal del paquete una vez confirmado.

| Carpeta | Contenido propuesto | Grupos |
| --- | --- | --- |
| `01-Robot` | Brazo, armario y bandeja de alimentación | `ROB`, `CAB` |
| `02-Conveyor_1` | Banda 1, perforación, giro y soportes de cámara | `CV1`, `S1S3`, `S2`, `S2S4` |
| `03-Conveyor_2` | Banda 2, alineación, estampado y salida | `CV2`, `S5`, `S6`, `S7` |
| `04-Shared` | Material común y empujadores de las estaciones 4 y 7 | `SHR`, `S4S7` |

Los nombres funcionales y las subcarpetas aprovechan el borrador local [ignore.xls](SW%20PKNGO/ignore.xls) como referencia secundaria. Los números de ítem se han tomado de la BOM de SOLIDWORKS. La presencia de un componente en distintas partidas no se interpreta como una instrucción para duplicar su archivo.

## Archivos sin partida en la BOM

| Archivo | Propuesta condicionada |
| --- | --- |
| [Ensamble_Principal.SLDASM](SW%20PKNGO/Ensamble_Principal.SLDASM) | Candidato principal. Si se confirma como raíz activa, mantenerlo en la raíz y usar `AURA2-CELL_Assy.SLDASM`. |
| [Ensamble_Principal(2).SLDASM](SW%20PKNGO/Ensamble_Principal%282%29.SLDASM) | Mantener el nombre y la ubicación hasta confirmar si es una variante, una referencia del principal o una copia. |
| [Ensamblaje robot.SLDASM](SW%20PKNGO/Ensamblaje%20robot.SLDASM) | Mantener el nombre hasta confirmar su uso. Si corresponde al conjunto de base de la célula, candidato `01-Robot/AURA2-ROB_BaseAssy.SLDASM`. |
| [plataforma_placa.SLDPRT](SW%20PKNGO/plataforma_placa.SLDPRT) | Mantener el nombre hasta identificar su función y ensamblaje padre. |

## Propuesta por archivo

Los destinos son relativos a la raíz del paquete. Las filas de revisión identifican decisiones pendientes antes de aplicar la propuesta.

### 01-Robot

| Archivo actual | Ítems BOM | Nombre propuesto | Carpeta propuesta | Revisión |
| --- | --- | --- | --- | --- |
| [Robot.SLDASM](SW%20PKNGO/01-Robot/ROB-ArmAssy.SLDASM) | `1` | `1-ROB_RobotAssy.SLDASM` | `01-Robot/03-Arm` | Confirmar la designación del robot si se quiere incorporar al nombre. |
| [Base robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Base.SLDPRT) | `1.1` | `1.1-ROB_Base.SLDPRT` | `01-Robot/03-Arm` | — |
| [2do nivel robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl2.SLDPRT) | `1.2` | `1.2-ROB_Lvl2.SLDPRT` | `01-Robot/03-Arm` | — |
| [3er nivel robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl3.SLDPRT) | `1.3` | `1.3-ROB_Lvl3.SLDPRT` | `01-Robot/03-Arm` | — |
| [Motor nivel 3.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl3Motor.SLDPRT) | `1.4` | `1.4-ROB_Lvl3Motor.SLDPRT` | `01-Robot/03-Arm` | — |
| [4to nivel robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl4.SLDPRT) | `1.5` | `1.5-ROB_Lvl4.SLDPRT` | `01-Robot/03-Arm` | La referencia agrupa los dos archivos del nivel 4. Confirmar su función. |
| [5to nivel.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl5.SLDPRT) | `1.6` | `1.6-ROB_Lvl5.SLDPRT` | `01-Robot/03-Arm` | — |
| [6to nivel robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl6.SLDPRT) | `1.7` | `1.7-ROB_Lvl6.SLDPRT` | `01-Robot/03-Arm` | — |
| [7mo nivel robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl7.SLDPRT) | `1.8` | `1.8-ROB_Lvl7.SLDPRT` | `01-Robot/03-Arm` | — |
| [Motor nivel nivel 7.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl7Motor.SLDPRT) | `1.9` | `1.9-ROB_Lvl7Motor.SLDPRT` | `01-Robot/03-Arm` | — |
| [9no nivel robot.SLDPRT](SW%20PKNGO/01-Robot/ROB-Lvl9.SLDPRT) | `1.10` | `1.10-ROB_Lvl9.SLDPRT` | `01-Robot/03-Arm` | El BOM actual indica nivel 9. La referencia lo llamó nivel 8. |
| [Motor ultimo nivel.SLDPRT](SW%20PKNGO/01-Robot/ROB-FinalLvlMotor.SLDPRT) | `1.11` | `1.11-ROB_FinalLvlMotor.SLDPRT` | `01-Robot/03-Arm` | — |
| [4to nivel robot_1.SLDPRT](SW%20PKNGO/01-Robot/4to%20nivel%20robot_1.SLDPRT) | `1.12` | `1.12-ROB_Lvl4Alt.SLDPRT` | `01-Robot/03-Arm` | Segundo archivo del nivel 4. Confirmar su función. |
| [Ensamblaje entrenador robot 2.SLDASM](SW%20PKNGO/01-Robot/CAB-Assy.SLDASM) | `2` | `2-CAB_Assy.SLDASM` | `01-Robot/02-Cabinet` | — |
| [Placa robot.SLDPRT](SW%20PKNGO/01-Robot/CAB-RobotPlate.SLDPRT) | `2.1` | `2.1-CAB_RobotPlate.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Mesa de aluminio.SLDPRT](SW%20PKNGO/01-Robot/CAB-AlumFrame.SLDPRT) | `2.2` | `2.2-CAB_AlumFrame.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Chapa trasera ACERO.SLDPRT](SW%20PKNGO/01-Robot/CAB-SteelPanel.SLDPRT) | `2.3` | `2.3-CAB_SteelPanel.SLDPRT` | `01-Robot/02-Cabinet` | El BOM actual indica chapa trasera. La referencia indica panel lateral. |
| [Placa (esquinas cortadas) robot.SLDPRT](SW%20PKNGO/01-Robot/CAB-BottomPlate.SLDPRT) | `2.4` | `2.4-CAB_BottomPlate.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Placa controles.SLDPRT](SW%20PKNGO/01-Robot/CAB-ControlPanel.SLDPRT) | `2.5` | `2.5-CAB_ControlPanel.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Placa paralela a controles.SLDPRT](SW%20PKNGO/01-Robot/CAB-OppositeControlPanel.SLDPRT) | `2.6` | `2.6-CAB_OppositeControlPanel.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Patas mesa.SLDPRT](SW%20PKNGO/01-Robot/CAB-LvlFoot.SLDPRT) | `2.7` | `2.7-CAB_LvlFoot.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Puerta.SLDPRT](SW%20PKNGO/01-Robot/CAB-Door.SLDPRT) | `2.8` | `2.8-CAB_Door.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Bisagra 1.SLDPRT](SW%20PKNGO/01-Robot/CAB-HingeLeaf1.SLDPRT) | `2.9` | `2.9-CAB_HingeLeaf1.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Bisagra pasador.SLDPRT](SW%20PKNGO/01-Robot/CAB-HingePin.SLDPRT) | `2.10` | `2.10-CAB_HingePin.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Bisagra 2.SLDPRT](SW%20PKNGO/01-Robot/CAB-HingeLeaf2.SLDPRT) | `2.11` | `2.11-CAB_HingeLeaf2.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Apoyo de placa.SLDPRT](SW%20PKNGO/01-Robot/CAB-PlateBrace.SLDPRT) | `2.12` | `2.12-CAB_PlateBrace.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Chapa soporte electrico.SLDPRT](SW%20PKNGO/01-Robot/CAB-ElectricalPlate.SLDPRT) | `2.13` | `2.13-CAB_ElectricalPlate.SLDPRT` | `01-Robot/02-Cabinet` | — |
| [Lector codigo de barras.SLDPRT](SW%20PKNGO/02-BANDA%201/02.5-BARC/Lector%20codigo%20de%20barras.SLDPRT) | `3` | `Lector codigo de barras.SLDPRT` | `01-Robot/02-Cabinet` | Confirmar modelo, procedencia y ubicación antes de decidir el nombre. |
| [Soporte de lector.SLDPRT](SW%20PKNGO/02-BANDA%201/02.5-BARC/C1BAR-ReaderBkt.SLDPRT) | `4` | `4-CAB_BarcodeReaderBracket.SLDPRT` | `01-Robot/02-Cabinet` | Confirmar ubicación en la celda. |
| [Caja Alamacenamiento Inicial.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-FeedTray.SLDPRT) | `33` | `33-ROB_FeedTray.SLDPRT` | `01-Robot/01-Feed Tray` | La base derivada figura fuera del BOM de referencia. |

### 02-Conveyor_1

| Archivo actual | Ítems BOM | Nombre propuesto | Carpeta propuesta | Revisión |
| --- | --- | --- | --- | --- |
| [Assem11.SLDASM](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-PushAssy.SLDASM) | `6` | `6-S1S3_PusherAssyE2.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | Confirmar qué estación de perforación utiliza la variante E2. |
| [Empujador_Cilindros_V2_E2.SLDASM](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-PushMechAssy-V2.SLDASM) | `6.2` | `6.2-S1S3_PusherE2.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Empujador.SLDPRT](SW%20PKNGO/05-Shared/SHR-PushHead.SLDPRT) | `6.2.1`, `11.1.1` | `6.2.1-S1S3_PusherHead.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Empujador_Cilindros_2_E2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-PushRod.SLDPRT) | `6.2.2` | `6.2.2-S1S3_PusherRodE2.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Fijador_Caja_Corto_V2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-ShortBoxRetainer-V2.SLDPRT) | `6.3` | `6.3-S1S3_ShortBoxRetainerV2.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Soporte_Piston_Pasantes.SLDPRT](SW%20PKNGO/05-Shared/SHR-CylBkt.SLDPRT) | `6.4`, `11.3` | `6.4-S1S3_CylBracket.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Assem12.SLDASM](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-SenAssy.SLDASM) | `7` | `7-S1S3_SenAssyAlt.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/02-Sensors` | Confirmar qué estación utiliza esta variante del conjunto de sensores. |
| [Pieza_Adicional_2_1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_2_1.SLDPRT) | `7.3` | `7.3-S1S3_SenBracketAlt.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/02-Sensors` | Confirmar función y geometría en SolidWorks. |
| [Assem13.SLDASM](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-HopAssy.SLDASM) | `8` | `8-S1S3_HopAssyAlt.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling` | Confirmar qué estación utiliza esta variante de tolva. |
| [Porta_Cilindros_Z1_1.SLDASM](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-Hop.SLDASM) | `8.1` | `8.1-S1S3_HopAlt.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar diferencias con la otra variante antes de aprobar. |
| [Chapa1_1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/C1E3-HopPanel1.SLDPRT) | `8.1.1` | `8.1.1-S1S3_HopPanel1Alt.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar diferencias con la otra variante antes de aprobar. |
| [Chapa2.SLDPRT](SW%20PKNGO/05-Shared/SHR-HopPanel2.SLDPRT) | `8.1.2`, `13.2.2` | `8.1.2-S1S3_HopPanel2.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Chapa3.SLDPRT](SW%20PKNGO/05-Shared/SHR-HopPanel3.SLDPRT) | `8.1.3`, `13.2.3` | `8.1.3-S1S3_HopPanel3.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Division_1.SLDPRT](SW%20PKNGO/05-Shared/SHR-HopDivider1.SLDPRT) | `8.1.4`, `13.2.4` | `8.1.4-S1S3_HopDivider1.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Division_2.SLDPRT](SW%20PKNGO/05-Shared/SHR-HopDivider2.SLDPRT) | `8.1.5`, `13.2.5` | `8.1.5-S1S3_HopDivider2.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Chapa4.SLDPRT](SW%20PKNGO/05-Shared/SHR-HopPanel4.SLDPRT) | `8.1.6`, `13.2.6` | `8.1.6-S1S3_HopPanel4.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Base_Tolva_Cilindros.SLDPRT](SW%20PKNGO/05-Shared/SHR-HopBase.SLDPRT) | `8.1.7`, `13.2.7` | `8.1.7-S1S3_HopBase.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [WL100-2#44##-S255037.SLDASM](SW%20PKNGO/05-Shared/WL100-2%2344%23%23-S255037.SLDASM) | `8.2`, `13.5` | `WL100-2#44##-S255037.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Conservar el nombre. Confirmar el modelo de sensor instalado. |
| [Kopie von Empfaengerstrahl_3D-MARKETINGMODELL_S255037.SLDPRT](SW%20PKNGO/05-Shared/Kopie%20von%20Empfaengerstrahl_3D-MARKETINGMODELL_S255037.SLDPRT) | `8.2.1`, `13.5.1` | `Kopie von Empfaengerstrahl_3D-MARKETINGMODELL_S255037.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Conservar el nombre de catálogo. |
| [Kopie von Sendestrahl_3D-MARKETINGMODELL_S255037.SLDPRT](SW%20PKNGO/05-Shared/Kopie%20von%20Sendestrahl_3D-MARKETINGMODELL_S255037.SLDPRT) | `8.2.2`, `13.5.2` | `Kopie von Sendestrahl_3D-MARKETINGMODELL_S255037.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Conservar el nombre de catálogo. |
| [Kopie von WL100L_Connector_3D-MARKETINGMODELL_S255037.SLDPRT](SW%20PKNGO/05-Shared/Kopie%20von%20WL100L_Connector_3D-MARKETINGMODELL_S255037.SLDPRT) | `8.2.3`, `13.5.3` | `Kopie von WL100L_Connector_3D-MARKETINGMODELL_S255037.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Conservar el nombre de catálogo. |
| [Prueba_1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/Prueba_1.SLDPRT) | `8.3` | `Prueba_1.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Identificar la función de la pieza antes de renombrarla. |
| [Pieza_Adicional_3_2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_3_2.SLDPRT) | `8.4` | `8.4-S1S3_HopAddon3_2.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar función y geometría en SolidWorks. |
| [Pieza_Adicional_3_1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_3_1.SLDPRT) | `8.5` | `8.5-S1S3_HopAddon3_1.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar función y geometría en SolidWorks. |
| [Pieza_Adicional_3.SLDPRT](SW%20PKNGO/02-BANDA%201/02.3-EST%203/Pieza_Adicional_3.SLDPRT) | `8.6` | `8.6-S1S3_HopAddon3.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar función y geometría en SolidWorks. |
| [Assem10.SLDASM](SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnDriveAssy.SLDASM) | `9` | `9-S2_TurnDriveAssy.SLDASM` | `02-Conveyor_1/02-Station 2 - turning` | Asignación basada en el accionamiento 1845713 y la cuna de giro. |
| [Acople_Giro.SLDPRT](SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnCoupling.SLDPRT) | `9.1` | `9.1-S2_TurnCoupling.SLDPRT` | `02-Conveyor_1/02-Station 2 - turning` | — |
| [Caja_Rotacion.SLDPRT](SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-PartCradle.SLDPRT) | `9.2` | `9.2-S2_PartCradle.SLDPRT` | `02-Conveyor_1/02-Station 2 - turning` | — |
| [1845713 DRVS-16-90-P--(45).SLDASM](SW%20PKNGO/02-BANDA%201/02.2-EST%202/1845713%20DRVS-16-90-P--%2845%29.SLDASM) | `9.3` | `1845713 DRVS-16-90-P--(45).SLDASM` | `02-Conveyor_1/02-Station 2 - turning` | Conservar el nombre de catálogo. |
| [1845713 DRVS-16-90-P_gehaeuse.SLDPRT](SW%20PKNGO/02-BANDA%201/02.2-EST%202/1845713%20DRVS-16-90-P_gehaeuse.SLDPRT) | `9.3.1` | `1845713 DRVS-16-90-P_gehaeuse.SLDPRT` | `02-Conveyor_1/02-Station 2 - turning` | Conservar el nombre de catálogo. |
| [1845713 DRVS-16-90-P--(45)_welle.SLDPRT](SW%20PKNGO/02-BANDA%201/02.2-EST%202/1845713%20DRVS-16-90-P--%2845%29_welle.SLDPRT) | `9.3.2` | `1845713 DRVS-16-90-P--(45)_welle.SLDPRT` | `02-Conveyor_1/02-Station 2 - turning` | Conservar el nombre de catálogo. |
| [Assem9.SLDASM](SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnSenAssy.SLDASM) | `10` | `10-S2_TurnAssy.SLDASM` | `02-Conveyor_1/02-Station 2 - turning` | El BOM actual muestra este soporte y el accionamiento en dos subconjuntos. |
| [Soporte_Giro_Pieza.SLDPRT](SW%20PKNGO/02-BANDA%201/02.2-EST%202/C1E2-TurnBkt.SLDPRT) | `10.1` | `10.1-S2_TurnBracket.SLDPRT` | `02-Conveyor_1/02-Station 2 - turning` | — |
| [Assem7.SLDASM](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-PushAssy.SLDASM) | `11` | `11-S1S3_PusherAssy.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | Confirmar la asignación frente al empujador alternativo del ítem 6. |
| [Empujador_Cilindros_V2.SLDASM](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-PushMechAssy-V2.SLDASM) | `11.1` | `11.1-S1S3_Pusher.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Empujador_Cilindros_2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-PushRod.SLDPRT) | `11.1.2` | `11.1.2-S1S3_PusherRod.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Fijador_Caja_2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-BoxRetainer.SLDPRT) | `11.4` | `11.4-S1S3_BoxRetainer.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/03-Pusher` | — |
| [Assem6.SLDASM](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-SenAssy.SLDASM) | `12` | `12-S1S3_SenAssy.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/02-Sensors` | Confirmar la asignación frente al conjunto de sensores del ítem 7. |
| [Pieza_Adicional_2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_2.SLDPRT) | `12.2` | `12.2-S1S3_SenBracket.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/02-Sensors` | Confirmar función y geometría en SolidWorks. |
| [Assem8.SLDASM](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-HopAssy.SLDASM) | `13` | `13-S1S3_HopAssy.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling` | Confirmar la asignación frente a la variante de tolva del ítem 8. |
| [Prueba.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/Prueba.SLDPRT) | `13.1` | `Prueba.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Identificar la función de la pieza antes de renombrarla. |
| [Porta_Cilindros_Z1.SLDASM](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-Hop.SLDASM) | `13.2` | `13.2-S1S3_Hop.SLDASM` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Chapa1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/C1E1-HopPanel1.SLDPRT) | `13.2.1` | `13.2.1-S1S3_HopPanel1.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | — |
| [Pieza_Adicional_1_2.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_1_2.SLDPRT) | `13.3` | `13.3-S1S3_HopBracket.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar función y geometría en SolidWorks. |
| [Pieza_Adicional_1_1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_1_1.SLDPRT) | `13.4` | `13.4-S1S3_HopAddon1_1.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar función y geometría en SolidWorks. |
| [Pieza_Adicional_1.SLDPRT](SW%20PKNGO/02-BANDA%201/02.1-EST%201/Pieza_Adicional_1.SLDPRT) | `13.6` | `13.6-S1S3_HopBlock.SLDPRT` | `02-Conveyor_1/01-Stations 1 and 3 - drilling/01-Hopper` | Confirmar función y geometría en SolidWorks. |
| [BANDA 01.SLDASM](SW%20PKNGO/02-BANDA%201/C1-BeltAssy.SLDASM) | `14` | `14-CV1_Assy.SLDASM` | `02-Conveyor_1` | — |
| [Banda 1.SLDPRT](SW%20PKNGO/02-BANDA%201/C1-BeltModel.SLDPRT) | `14.1` | `14.1-CV1_BeltModel.SLDPRT` | `02-Conveyor_1` | — |
| [Soporte_Cam_N2.SLDPRT](SW%20PKNGO/02-BANDA%201/C1-CamBkt-N2.SLDPRT) | `16` | `16-S2S4_CameraBracketN2.SLDPRT` | `02-Conveyor_1/04-Stations 2 and 4 - camera mount` | Confirmar ubicación en la celda. |
| [Soporte_Cam.SLDPRT](SW%20PKNGO/02-BANDA%201/C1-CamBkt.SLDPRT) | `17` | `17-S2S4_CameraBracket.SLDPRT` | `02-Conveyor_1/04-Stations 2 and 4 - camera mount` | — |
| [Camara_V2.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-Cam-V2.SLDPRT) | `38` | `38-S2S4_CameraV2.SLDPRT` | `02-Conveyor_1/04-Stations 2 and 4 - camera mount` | Confirmar ubicación en la celda. |

### 03-Conveyor_2

| Archivo actual | Ítems BOM | Nombre propuesto | Carpeta propuesta | Revisión |
| --- | --- | --- | --- | --- |
| [Mesa_Final.SLDASM](SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-OutfeedTable.SLDASM) | `22` | `22-S7_OutfeedTable.SLDASM` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | — |
| [Mesa_Final_1.SLDPRT](SW%20PKNGO/03-BANDA%202/03.3-PUSH/Mesa_Final_1.SLDPRT) | `22.1` | `22.1-S7_TablePart1.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar función y geometría en SolidWorks. |
| [Mesa_Final_P1.SLDPRT](SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-TableDeck.SLDPRT) | `22.2` | `22.2-S7_TableDeck.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | — |
| [Mesa_Final_PZ1.SLDPRT](SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-TableSupport.SLDPRT) | `22.3` | `22.3-S7_TableSupport.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | — |
| [Almohadilla_Presión.SLDPRT](SW%20PKNGO/03-BANDA%202/03.2-EST%202/C2E2-PressurePad.SLDPRT) | `24` | `24-S6_PressurePad.SLDPRT` | `03-Conveyor_2/06-Station 6 - stamper` | — |
| [Soporte_Presion_Pieza.SLDPRT](SW%20PKNGO/03-BANDA%202/03.2-EST%202/C2E2-StampBkt.SLDPRT) | `26` | `26-S6_StampBracket.SLDPRT` | `03-Conveyor_2/06-Station 6 - stamper` | — |
| [Assem15.SLDASM](SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-SenAssy.SLDASM) | `27` | `27-S5_SenAssy.SLDASM` | `03-Conveyor_2/05-Station 5 - aligner` | — |
| [Pieza_Adicional_5.SLDPRT](SW%20PKNGO/03-BANDA%202/03.1-EST%201/Pieza_Adicional_5.SLDPRT) | `27.1` | `27.1-S5_SenBracket.SLDPRT` | `03-Conveyor_2/05-Station 5 - aligner` | Confirmar función y geometría en SolidWorks. |
| [Assem16.SLDASM](SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-AlignAssy.SLDASM) | `28` | `28-S5_AlignAssy.SLDASM` | `03-Conveyor_2/05-Station 5 - aligner` | — |
| [Soporte_Piston_Pasantes_Pequeño_V2.SLDPRT](SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-SmallCylBkt-V2.SLDPRT) | `28.2` | `28.2-S5_SmallCylBracketV2.SLDPRT` | `03-Conveyor_2/05-Station 5 - aligner` | — |
| [Pieza_Adicional_6.SLDPRT](SW%20PKNGO/03-BANDA%202/03.1-EST%201/Pieza_Adicional_6.SLDPRT) | `28.3` | `28.3-S5_AlignBracket.SLDPRT` | `03-Conveyor_2/05-Station 5 - aligner` | Confirmar función y geometría en SolidWorks. |
| [Soporte_Piston_Pasantes_Pequeño.SLDPRT](SW%20PKNGO/03-BANDA%202/03.1-EST%201/C2E1-SmallCylBkt.SLDPRT) | `28.4` | `28.4-S5_SmallCylBracket.SLDPRT` | `03-Conveyor_2/05-Station 5 - aligner` | — |
| [Banda2_Completa.SLDASM](SW%20PKNGO/03-BANDA%202/C2-BeltAssy.SLDASM) | `29` | `29-CV2_BeltAssy.SLDASM` | `03-Conveyor_2/01-Belt` | — |
| [Ensamblaje1.SLDASM](SW%20PKNGO/03-BANDA%202/C2-LegAssy.SLDASM) | `29.1` | `29.1-CV2_LegAssy.SLDASM` | `03-Conveyor_2/01-Belt` | — |
| [Pieza1.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-LegFrame.SLDPRT) | `29.1.1` | `29.1.1-CV2_LegFrame.SLDPRT` | `03-Conveyor_2/01-Belt` | La pieza de origen derivada figura fuera del BOM de referencia. |
| [Lateral.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-SidePlate.SLDPRT) | `29.2` | `29.2-CV2_SidePlate.SLDPRT` | `03-Conveyor_2/01-Belt` | — |
| [Eje_Lateral.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-SideShaft.SLDPRT) | `29.3` | `29.3-CV2_SideShaft.SLDPRT` | `03-Conveyor_2/01-Belt` | — |
| [Eje.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-Shaft.SLDPRT) | `29.4` | `29.4-CV2_Shaft.SLDPRT` | `03-Conveyor_2/01-Belt` | — |
| [Base_Banda.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-BeltBed.SLDPRT) | `29.5` | `29.5-CV2_BeltBed.SLDPRT` | `03-Conveyor_2/01-Belt` | — |
| [Banda_Cuero.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-Belt.SLDPRT) | `29.6` | `29.6-CV2_Belt.SLDPRT` | `03-Conveyor_2/01-Belt` | — |
| [Assem5.SLDASM](SW%20PKNGO/03-BANDA%202/C2-CamAssy.SLDASM) | `30` | `30-S7_CameraAssy.SLDASM` | `03-Conveyor_2/07-Station 7 - pusher2/01-Camera` | — |
| [9064-9003.SLDPRT](SW%20PKNGO/03-BANDA%202/9064-9003.SLDPRT) | `30.1` | `9064-9003.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/01-Camera` | Conservar el nombre de catálogo. |
| [Soporte_Cam_Presion.SLDPRT](SW%20PKNGO/03-BANDA%202/C2-CamBkt.SLDPRT) | `30.2` | `30.2-S7_CameraBracket.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/01-Camera` | — |
| [Base de almacen.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-StorageBase.SLDPRT) | `31` | `31-S7_StorageBase.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar ubicación en la celda. |
| [Caja_Rechazos.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-RejectBin.SLDPRT) | `32` | `32-S7_RejectBin.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar ubicación en la celda. |
| [Caja P Terminados-01.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-FinishedPartsBin.SLDPRT) | `34` | `34-S7_FinishedPartsBin.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar ubicación en la celda. |
| [Caja Redondo.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-RoundPartBin.SLDPRT) | `35` | `35-S7_RoundPartBin.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar ubicación en la celda. |
| [Caja_Cuadrado.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-SquarePartBin.SLDPRT) | `36` | `36-S7_SquarePartBin.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar ubicación en la celda. |
| [Caja_Triangulo.SLDPRT](SW%20PKNGO/04-EXTRAS/EXT-TrianglePartBin.SLDPRT) | `37` | `37-S7_TrianglePartBin.SLDPRT` | `03-Conveyor_2/07-Station 7 - pusher2/02-Outfeed` | Confirmar ubicación en la celda. |

### 04-Shared

| Archivo actual | Ítems BOM | Nombre propuesto | Carpeta propuesta | Revisión |
| --- | --- | --- | --- | --- |
| [Assem14.SLDASM](SW%20PKNGO/02-BANDA%201/02.4-PUSH/C1P-PushAssy.SLDASM) | `5` | `5-S4S7_PusherAssy.SLDASM` | `04-Shared/01-Stations 4 and 7 - pusher` | Confirmar si corresponde a la estación 4 o 7. |
| [CambioEstacion_Bandas.SLDPRT](SW%20PKNGO/05-Shared/SHR-TransferPlate.SLDPRT) | `5.1`, `21.4` | `5.1-S4S7_TransferPlate.SLDPRT` | `04-Shared/01-Stations 4 and 7 - pusher` | — |
| [E3T_CD13.SLDASM](SW%20PKNGO/05-Shared/E3T_CD13.SLDASM) | `5.2`, `7.1`, `10.2`, `12.1`, `21.2`, `23`, `27.3` | `E3T_CD13.SLDASM` | `04-Shared/03-Sensors/01-E3T-CD13` | Conservar el nombre de catálogo. |
| [E3T_CD13_WASHER.SLDPRT](SW%20PKNGO/05-Shared/E3T_CD13_WASHER.SLDPRT) | `5.2.1`, `7.1.1`, `10.2.1`, `12.1.1`, `21.2.1`, `23.1`, `27.3.1` | `E3T_CD13_WASHER.SLDPRT` | `04-Shared/03-Sensors/01-E3T-CD13` | Conservar el nombre de catálogo. |
| [E3T_CD13_BASE.SLDPRT](SW%20PKNGO/05-Shared/E3T_CD13_BASE.SLDPRT) | `5.2.2`, `7.1.2`, `10.2.2`, `12.1.2`, `21.2.2`, `23.2`, `27.3.2` | `E3T_CD13_BASE.SLDPRT` | `04-Shared/03-Sensors/01-E3T-CD13` | Conservar el nombre de catálogo. |
| [E3T_CD13_NUT.SLDPRT](SW%20PKNGO/05-Shared/E3T_CD13_NUT.SLDPRT) | `5.2.3`, `7.1.3`, `10.2.3`, `12.1.3`, `21.2.3`, `23.3`, `27.3.3` | `E3T_CD13_NUT.SLDPRT` | `04-Shared/03-Sensors/01-E3T-CD13` | Conservar el nombre de catálogo. |
| [19250 DSNU-25-160-PPV-A---(0).SLDASM](SW%20PKNGO/02-BANDA%201/02.4-PUSH/19250%20DSNU-25-160-PPV-A---%280%29.SLDASM) | `5.3` | `19250 DSNU-25-160-PPV-A---(0).SLDASM` | `04-Shared/01-Stations 4 and 7 - pusher/01-Cylinder` | Conservar el nombre. El archivo SolidWorks indica DSNU. La referencia de Inventor indica DSNUL. |
| [19250 DSNU-25-160-PPV---(A----0-ZR).SLDPRT](SW%20PKNGO/05-Shared/19250%20DSNU-25-160-PPV---%28A----0-ZR%29.SLDPRT) | `5.3.1`, `21.1.1` | `19250 DSNU-25-160-PPV---(A----0-ZR).SLDPRT` | `04-Shared/01-Stations 4 and 7 - pusher/01-Cylinder` | Conservar el nombre de catálogo. |
| [DIN-439-B - M22x1.5(F).SLDPRT](SW%20PKNGO/05-Shared/DIN-439-B%20-%20M22x1.5%28F%29.SLDPRT) | `5.3.2`, `21.1.2` | `DIN-439-B - M22x1.5(F).SLDPRT` | `04-Shared/01-Stations 4 and 7 - pusher/01-Cylinder` | Conservar el nombre de catálogo. |
| [19250 DSNU-25-160-PPV---(A---00--0-KS).SLDPRT](SW%20PKNGO/05-Shared/19250%20DSNU-25-160-PPV---%28A---00--0-KS%29.SLDPRT) | `5.3.3`, `21.1.3` | `19250 DSNU-25-160-PPV---(A---00--0-KS).SLDPRT` | `04-Shared/01-Stations 4 and 7 - pusher/01-Cylinder` | Conservar el nombre de catálogo. |
| [DIN-439-B - M10x1.25(F).SLDPRT](SW%20PKNGO/05-Shared/DIN-439-B%20-%20M10x1.25%28F%29.SLDPRT) | `5.3.4`, `6.1.3`, `11.2.3`, `21.1.4`, `25.3`, `28.1.3` | `DIN-439-B - M10x1.25(F).SLDPRT` | `04-Shared/05-Hardware` | Conservar el nombre de catálogo. |
| [Soporte_CambioEstacion_Bandas.SLDPRT](SW%20PKNGO/05-Shared/SHR-MountBkt.SLDPRT) | `5.4`, `21.3` | `5.4-S4S7_MountBracket.SLDPRT` | `04-Shared/01-Stations 4 and 7 - pusher` | — |
| [FinalBanda.SLDPRT](SW%20PKNGO/05-Shared/SHR-EndPlate.SLDPRT) | `5.5`, `21.5` | `5.5-S4S7_EndPlate.SLDPRT` | `04-Shared/01-Stations 4 and 7 - pusher` | — |
| [163309 DNC-32-100-PPV-A---(asm_0)_1.SLDASM](SW%20PKNGO/02-BANDA%201/02.3-EST%203/163309%20DNC-32-100-PPV-A---%28asm_0%29_1.SLDASM) | `6.1` | `163309 DNC-32-100-PPV-A---(asm_0)_1.SLDASM` | `04-Shared/04-Pneumatics/01-id163309` | Conservar el nombre. Conservar el modelo del archivo original. Confirmar la variante. |
| [163309 DNC-32-100---(ZR).SLDPRT](SW%20PKNGO/05-Shared/163309%20DNC-32-100---%28ZR%29.SLDPRT) | `6.1.1`, `11.2.1`, `25.1`, `28.1.1` | `163309 DNC-32-100---(ZR).SLDPRT` | `04-Shared/04-Pneumatics/01-id163309` | Conservar el nombre de catálogo. |
| [DNC-32-100---(KS).SLDPRT](SW%20PKNGO/05-Shared/DNC-32-100---%28KS%29.SLDPRT) | `6.1.2`, `11.2.2`, `25.2`, `28.1.2` | `DNC-32-100---(KS).SLDPRT` | `04-Shared/04-Pneumatics/01-id163309` | Conservar el nombre de catálogo. |
| [Base_Sensores_V2.SLDPRT](SW%20PKNGO/05-Shared/SHR-SenPlate-V2.SLDPRT) | `7.2`, `12.3`, `27.2` | `7.2-SHR_SenPlate.SLDPRT` | `04-Shared/03-Sensors` | — |
| [163309 DNC-32-100-PPV-A---(asm_0).SLDASM](SW%20PKNGO/02-BANDA%201/02.1-EST%201/163309%20DNC-32-100-PPV-A---%28asm_0%29.SLDASM) | `11.2` | `163309 DNC-32-100-PPV-A---(asm_0).SLDASM` | `04-Shared/04-Pneumatics/01-id163309` | Conservar el nombre de catálogo. |
| [Pata banda 1.SLDPRT](SW%20PKNGO/05-Shared/SHR-LvlFoot.SLDPRT) | `14.2`, `29.7` | `14.2-SHR_LvlFoot.SLDPRT` | `04-Shared/02-Conveyor Feet` | — |
| [S65V_colorsensors_IGES.SLDPRT](SW%20PKNGO/02-BANDA%201/S65V_colorsensors_IGES.SLDPRT) | `15` | `S65V_colorsensors_IGES.SLDPRT` | `04-Shared/03-Sensors` | Conservar el nombre. Confirmar ubicación en la celda. |
| [Soporte_Sensor_Color.SLDPRT](SW%20PKNGO/02-BANDA%201/C1-ColorSenBkt.SLDPRT) | `18` | `18-SHR_ColorSensorBracket.SLDPRT` | `04-Shared/03-Sensors` | Confirmar ubicación en la celda. |
| [Soporte_Sensor_Color_V2.SLDPRT](SW%20PKNGO/02-BANDA%201/C1-ColorSenBkt-V2.SLDPRT) | `19` | `19-SHR_ColorSensorBracketV2.SLDPRT` | `04-Shared/03-Sensors` | Confirmar ubicación en la celda. |
| [Placa8mm.SLDPRT](SW%20PKNGO/02-BANDA%201/C1-Plate8mm.SLDPRT) | `20` | `20-SHR_Plate8mm.SLDPRT` | `04-Shared` | Confirmar el conjunto al que pertenece esta placa. |
| [Assem17.SLDASM](SW%20PKNGO/03-BANDA%202/03.3-PUSH/C2P-PushAssy.SLDASM) | `21` | `21-S4S7_PusherAssyAlt.SLDASM` | `04-Shared/01-Stations 4 and 7 - pusher` | Confirmar si corresponde a la estación 4 o 7. |
| [19250 DSNU-25-160-PPV-A---(0)_1.SLDASM](SW%20PKNGO/03-BANDA%202/03.3-PUSH/19250%20DSNU-25-160-PPV-A---%280%29_1.SLDASM) | `21.1` | `19250 DSNU-25-160-PPV-A---(0)_1.SLDASM` | `04-Shared/01-Stations 4 and 7 - pusher/01-Cylinder` | Conservar el nombre. Conservar el modelo del archivo original. Confirmar la variante. |
| [163309 DNC-32-100-PPV-A---(asm_0)_3.SLDASM](SW%20PKNGO/03-BANDA%202/03.2-EST%202/163309%20DNC-32-100-PPV-A---%28asm_0%29_3.SLDASM) | `25` | `163309 DNC-32-100-PPV-A---(asm_0)_3.SLDASM` | `04-Shared/04-Pneumatics/01-id163309` | Conservar el nombre. Conservar el modelo del archivo original. Confirmar la variante. |
| [163309 DNC-32-100-PPV-A---(asm_0)_2.SLDASM](SW%20PKNGO/03-BANDA%202/03.1-EST%201/163309%20DNC-32-100-PPV-A---%28asm_0%29_2.SLDASM) | `28.1` | `163309 DNC-32-100-PPV-A---(asm_0)_2.SLDASM` | `04-Shared/04-Pneumatics/01-id163309` | Conservar el nombre. Conservar el modelo del archivo original. Confirmar la variante. |

## Comprobación antes de aplicar

Confirmar el ensamblaje raíz, revisar sus referencias y contrastar las variantes con el árbol activo. Para una futura aplicación, usar una copia del paquete y actualizar las referencias con las funciones nativas de SOLIDWORKS. Comprobar la apertura del ensamblaje desde la copia organizada.

[Referencias de archivos en SOLIDWORKS](https://help.solidworks.com/2024/english/SolidWorks/sldworks/HIDD_FINDREFERENCES_HELP.htm) · [Utilidades de archivos de SOLIDWORKS](https://help.solidworks.com/2026/English/SolidWorks/sldworks/c_solidworks_file_utilities.htm)
