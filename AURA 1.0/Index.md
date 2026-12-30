# AURA 1.0 document index

Use this index to find the final SICMA21 FANUC robotic cell documents, open the editable project files, and locate earlier versions. Folder links show the project structure. If your Markdown viewer opens only file links, browse the corresponding folders under `TESIS - SICMA21` in File Explorer.

[AURA home](../Inicio%20-%20AURA.md) · [Cell software](#Cell%20software) · [Thesis summary](Resumen%20del%20Proyecto%20V1.0.md) · [AURA 2.0 index](../AURA%202.0/%C3%8Dndice%20AURA%202.0.md)

## Original SICMA21 mini production line

SICMA21 already had a training cell built around a FANUC robot and two conveyor belts. The proposed exercise was to move, inspect, and sort parts using sensors and barcode identification. At the start of the thesis, the conveyors were unwired and the cell lacked the field sensors, actuators, and wiring needed for that exercise. Andrés Villegas’s thesis brought the existing cell into service by designing the station hardware and integrating field devices, PLC and robot control, and SCADA supervision.

| What to look for | Where to find it |
| --- | --- |
| Photo of the cell before integration | [Celula Inicial.jpg](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Defensa/Imagenes%20Presentacion/Imagenes%20Apoyo/Celula%20Inicial.jpg). The same setup is presented on [defense slide 3, “Estado Inicial de la Célula”](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Defensa/Defensa%20TFG%20Oficial%20Andres%20Villegas%20PDF.pdf#page=3). |
| What was installed at the start | [Final thesis §3.2, “Diseño de la Célula”](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf#page=73), printed p. 71 / PDF p. 73. It records what was present, what was missing, and that the thesis author had no reference mechanical or electrical drawings available at the start. |
| What the line was intended to do | [Project proposal §3, “Planteamiento del problema”](TESIS%20-%20SICMA21/0.%20Fase%20Anteproyecto/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n..pdf#page=6), PDF pp. 6–7. It describes the training purpose and the intended manipulation, inspection, sorting, and barcode workflow. |
| Archived base layout and editable CAD | In [0. Modelado_Base](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21/1.%20Fase%20Proyecto/1.%20Desarrollo/0.%20Archivos%20Antiguos/0.%20Modelado_Base/), open the [Inventor project (.ipj)](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21/1.%20Fase%20Proyecto/1.%20Desarrollo/0.%20Archivos%20Antiguos/0.%20Modelado_Base/Ensamble%20con%20Pick%20n%20Place.ipj), [assembly (.iam)](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21/1.%20Fase%20Proyecto/1.%20Desarrollo/0.%20Archivos%20Antiguos/0.%20Modelado_Base/Ensamble%20con%20Pick%20n%20Place.iam) or [drawing (.idw)](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21/1.%20Fase%20Proyecto/1.%20Desarrollo/0.%20Archivos%20Antiguos/0.%20Modelado_Base/Ensamble%20con%20Pick%20n%20Place.idw). The [Pack and Go log](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21/1.%20Fase%20Proyecto/1.%20Desarrollo/0.%20Archivos%20Antiguos/0.%20Modelado_Base/packngo.log) dates the package to 7 February 2025. The same files are inside [Tesis SICMA21.zip](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21.zip). |

The archived CAD is a reference for the early design. Its exact relationship to the equipment as installed is unverified. I found no standalone report for the original build in `AURA 1.0`.

## Final thesis and drawings

| Document | What it contains |
| --- | --- |
| [Final thesis (PDF)](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Dise%C3%B1o%20y%20puesta%20a%20punto%20de%20una%20c%C3%A9lula%20rob%C3%B3tica%20industrial_Integraci%C3%B3n%20de%20las%20capas%20de%20Campo%2C%20Control%20y%20Supervisi%C3%B3n%20-%20Andr%C3%A9s%20Villegas.pdf) | Andrés Villegas’s report on the design and commissioning of the robotic cell across the field, control, and supervision layers. |
| [Mechanical drawings (PDF)](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Planos%20Mecanicos%20Celul%C3%A1%20Fanuc_Sicma21%20-%20Andr%C3%A9s%20Villegas.pdf) | Mechanical drawing set in the final documentation folder. |
| [Electrical drawings (PDF)](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Planos%20Electricos%20Celul%C3%A1%20Fanuc_Sicma21%20-%20Andr%C3%A9s%20Villegas.pdf) | Electrical drawing set in the final documentation folder. |
| [P&ID drawing (PDF)](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Plano_Diagrama_P%26ID_Fanuc_Sicma21%20-%20Andr%C3%A9s%20Villegas.pdf#page=1) | Final piping and instrumentation drawing. |
| [Thesis defense (PDF)](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Defensa/Defensa%20TFG%20Oficial%20Andres%20Villegas%20PDF.pdf) | Slide deck for reading or sharing. |
| [Thesis defense V2 (PPTX)](TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Defensa/Defensa%20TFG%20Oficial%20Andres%20Villegas%20V2.pptx) | Editable slide deck. The defense folder also contains a Prezi-labeled PPTX, an older-format PPT, and presentation media. |

## Design files and technical references

| Area | Where to look |
| --- | --- |
| Mechanical design | Open the [Inventor project (.ipj)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/1.%20Planos%20Mecanicos/0.%20Raíz%20del%20Proyecto/Célula_Fanuc_Sicma21.ipj) and the [main assembly (.iam)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/1.%20Planos%20Mecanicos/0.%20Raíz%20del%20Proyecto/Ensamble_Principal.iam). |
| Electrical design | Open the [EPLAN project (.elk)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/2.%20Planos%20Electricos/Célula%20Robotica%20SICMA21.elk). Equipment references, including Omron, Cognex, and Siemens manuals, are in [Manuales Electricos](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/2.%20Planos%20Electricos/Manuales%20Electricos/). |
| Design deliveries | Browse [0. Entregables](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/0.%20Entregables/) for mechanical deliveries 1–3, electrical deliveries 1–2, and the P&ID export. The mechanical deliveries include parts quantities and drawing summaries. |
| P&ID | See the [diagram (PDF)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/3.%20Planos%20P%26ID/Documentos%20Oficiales/Diagrama_P%26ID_Fanuc_Sicma21.pdf) and [project archive (RAR)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/3.%20Planos%20P%26ID/Diagrama_P%26ID_FANUC.rar). The instrumentation symbols reference is [ANSI/ISA 5.1 (2009)](TESIS%20-%20SICMA21/2.%20Fase%20Normativas/ANSI_ISA%205.1%202009.pdf). |
| Pneumatics | Open [Diagrama.ct](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/4.%20Diagrama%20Neumatico/Diagrama.ct) in `4. Diagrama Neumatico`, which also contains supporting folders. |
| Control logic | See the [Moore state diagram (PNG)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/4.%20FSM%20Moore/FSM_Celula_Fanuc_Sicma21.png) and [Fizzim source (.fzm)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/4.%20FSM%20Moore/FSM_Celula_Fanuc_SICMA21.fzm). |
| FANUC and DeviceNet | See the [FANUC DeviceNet manual (PDF)](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/4.%20Programacion/Comunicación_DeviceNET/Manual%20deviceNET%20Fanuc.pdf) and the [DeviceNet manuals folder](TESIS%20-%20SICMA21/1.%20Fase%20Proyecto/4.%20Programacion/Comunicaci%C3%B3n_DeviceNET/) for the R-J3iC maintenance and R30iA DeviceNet manuals. |
| SCADA and testing | Browse [SCADA screenshots](TESIS%20-%20SICMA21/Anexo/IMG%20SCADA/), [driver–PLC setup captures](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/Comunicacion%20Driver%20-%20PLC/), and [test screenshots](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/pRUEBAS/). Open the [FANUC cell data exchange workbook](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/Fichero_Intercambio_CelulaFanuc_V1.xlsx) or [I/O counts (Word)](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/Cantidad%20de%20entradas%20y%20salidad.docx). |

## Cell software

The [software folder](Software%20de%20la%20celda/) holds the projects and backups copied from the virtual machine. Each folder has a short usage note.

| Area | Contents |
| --- | --- |
| [PLC OMRON](Software%20de%20la%20celda/PLC%20OMRON/PLC%20OMRON.md) | Two editable CX-Programmer projects for the PLC, with DeviceNet and CX-Server files. |
| [Robot FANUC](Software%20de%20la%20celda/Robot%20FANUC/Robot%20FANUC.md) | Six teach-pendant programs, including T1–T4. |
| [OPC UA](Software%20de%20la%20celda/OPC%20UA/OPC%20UA.md) | KepServerEX tag export for the CJ1M and a simulation demo. |
| [SCADA Ignition](Software%20de%20la%20celda/SCADA%20Ignition/SCADA%20Ignition.md) | Vision project ZIP, extracted resources and two Gateway backups. |
| [Cell backups](Software%20de%20la%20celda/Respaldos%20de%20la%20celda/Respaldos%20de%20la%20celda.md) | Original archive with PLC and Toolbus/OPC packages. |

## Planning, drafts, and archive

| Folder | What to look for |
| --- | --- |
| [0. Fase Anteproyecto](TESIS%20-%20SICMA21/0.%20Fase%20Anteproyecto/) | Project proposal and intellectual property record. |
| [1.1. Fase Avances TG1](TESIS%20-%20SICMA21/1.1.%20Fase%20Avances%20TG1/) | [TG1 progress report (PDF)](TESIS%20-%20SICMA21/1.1.%20Fase%20Avances%20TG1/Avances%20TG1%20-%20Andr%C3%A9s%20Villegas%20-%201844591.pdf). |
| [4. Documento Borrador](TESIS%20-%20SICMA21/4.%20Documento%20Borrador/) | Editable thesis drafts in Word, including [V2 TFG Oficial.docx](TESIS%20-%20SICMA21/4.%20Documento%20Borrador/V2%20TFG%20Oficial.docx), plus a guide document and images. |
| [Anexo/Adiccional Tesis](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/) | [Project schedule (Excel)](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/Planificació_TFG%20-%20Dias.xlsx), [alternate thesis PDF](TESIS%20-%20SICMA21/Anexo/Adiccional%20Tesis/Documento%20Oficial/Documento%20TFG%20Oficial_Andres%20Villegas.pdf), Fizzim tools, and supporting material. |
| [Anexo/Guias](TESIS%20-%20SICMA21/Anexo/Guias/) | Example theses and technical reports. |
| [Anexo/Pruebas](TESIS%20-%20SICMA21/Anexo/Pruebas/) | Venturi prototypes and earlier CAD versions. The main `Anexo` folder also holds Venturi and additional-part Inventor models and STL exports. |
| [Anexo/Tesis _ documentos desactualizados](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/) | Older thesis and electrical design trees, with [Tesis SICMA21.zip](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Tesis%20SICMA21.zip) and [Diseño Electrico.zip](TESIS%20-%20SICMA21/Anexo/Tesis%20_%20documentos%20desactualizados/Dise%C3%B1o%20Electrico.zip). |

## Version notes

- Start with `5. Documentacion Final/Documentacion` for the thesis and drawing PDFs. The alternate thesis PDF under `Anexo` has different contents at the file level, and the two PDFs may represent different versions.
- The final drawing PDFs have byte-for-byte matches in `0. Entregables`. The mechanical set matches two PDFs in `Entrega 3`, the electrical set matches the PDF in `Entrega 1` and the one in the electrical deliveries folder, and the P&ID matches the PDF in `3. Diagrama P&ID`.
- The three DeviceNet PDFs match across `4. Programacion`, `5. Programacion`, and `6. Programacion`. The `Diagrama.ct` files in the two pneumatic folders also match.
- `_V` and `OldVersions` folders are visible alongside project files. This index groups bulk CAD assets, media, and version files by folder for easier browsing.

_Links checked against the vault on 2026-12-30._
