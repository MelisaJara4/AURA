# AURA 2.0 work log

Track commissioning actions in the [Phase 1 task list](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md).

## 2026-12-07

- Wrote a [speaking script for the December 11 meeting](06%20Entregables/Guion%20para%20la%20reuni%C3%B3n%20del%2011%20de%20diciembre%20de%202026.md) with project context and three decisions for attendees.

- Prepared the [December 11 meeting outline](03%20Bit%C3%A1cora/2026-12-07.md) with the modular station proposal, camera options from the selection report, and PLC data logging for future InduBrainAI integration.

- Published the [four-option camera and lens report](Comparativa%20de%20cámaras%20para%20AURA%202.0.md) and updated the AURA 2.0 index. The recommended hardware subtotal is €1,137 for three stations. Framing at the actual mounting distances and measurement repeatability remain unverified.

- Compared five camera and lens pairs for the confirmed 100 × 100 mm inspection area. Checked listed prices and estimated coverage at a nominal 250 mm working distance. The recommended Daheng MER2-160-75GC-P with the Basler C23-0824-5M lens costs about €379 per station for the camera and lens. Actual mounting distance, required insert-position tolerance, and live inspection remain unverified.

- Recommended the Daheng MER2-160-75GC-P as the common camera for all three stations at €273 per body. The revised working-distance limit is 250 mm and estimated belt speed is 50–100 mm/s. With a 100 × 100 mm inspection area assumed, an 8 mm C-mount lens at roughly 250 mm gives an estimated 150 × 112 mm field of view. Actual area dimensions, mounting clearance, insert tolerance, lighting, PLC integration, and moving-part performance still need verification. Measurements and training-image storage would run on a shared PC.

## 2026-12-04

- Published the [six-model camera comparison](Comparativa%20de%20cámaras%20para%20AURA%202.0.md), adding the Basler a2A1920-51gcIP67, Daheng MER2-503-23GC-P, and Hikrobot MV-CS020-10GC. Checked published specifications and camera-body prices. Field of view, placement tolerance, conveyor speed, and inspection performance remain unverified at the cell.

- Shortlisted the Basler a2A1920-51gcBAS (€384.38), Daheng MER2-160-75GC-P (€273), and Daheng MER2-302-37GC-P (€413) using public camera-body prices. The Basler is the first candidate for a common camera across all three stations. The price comparison used refurbished Cognex listings as a reference. Lens and lighting selection, enclosure requirements, PLC integration, and moving-part trials at all three stations remain open.

- Shortlisted three color GigE PoE cameras with global shutters and hardware triggering for a common model across all stations. Published camera-body prices were €273 for the Daheng MER2-160-75GC-P, €359 for the Basler a2A1920-51gcBAS, and €413 for the Daheng MER2-302-37GC-P. The €273 Daheng is the first trial candidate. Image logging and measurement would run on a shared PC. Lens selection, placement tolerance, and moving-part performance remain unverified.

- Defined preliminary requirements for replacing both In-Sight Micro cameras and the Checker 3G1. The inspections must distinguish part color, detect holes, and verify insert placement. The smallest known feature is 10 mm, the approximate maximum working distance is 150–200 mm, and parts may be moving. The preferred outputs are measurements and saved images for AI training. Field of view, placement tolerance, maximum belt speed, and live performance remain to be verified.

- Published the [technical review of AURA’s cameras](06%20Entregables/Revisi%C3%B3n%20t%C3%A9cnica%20de%20las%20c%C3%A1maras%20de%20AURA%202.0.md). Reviewed Cognex’s specifications and the documented Siemens integration options. Recommended a color upgrade where inspection requires it and testing the remaining cameras for reuse. Station acceptance criteria, installed firmware and live performance are pending.

- Cross-checked the [electrical drawings](../AURA%201.0/TESIS%20-%20SICMA21/5.%20Documentacion%20Final/Documentacion/Planos%20Electricos%20Celul%C3%A1%20Fanuc_Sicma21%20-%20Andr%C3%A9s%20Villegas.pdf) (pp. 52–53, 56), [diagnostic photos](00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md), and Cognex documentation. Conveyor 1 has two documented monochrome In-Sight Micro cameras (shared hardware type `821-0002-5R A`) for part inspection. Conveyor 2 has one Checker 3G1 for checking part position. The Datalogic DS2100 is the documented barcode-reader family. The exact In-Sight models, reader variant, current camera jobs, and live pass/fail operation remain unverified.

- Created the [AURA 2.0 Canva presentation](https://canva.link/ia5pd8o6368s5vg) from the preliminary project report v0.2. Checked the eight slides for the seven findings, the three proposed milestones, and the pending validation criteria.

## 2026-11-30

- Formalized the [cell diagnosis](00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md) with seven issue IDs, the recorded priorities, candidate fixes, and pending functional checks. Reviewed the available photos. A dedicated photo of the cylinder supports is still missing, and current FANUC and conveyor operation remains unverified.
- Revised the [preliminary AURA 2.0 project report](06%20Entregables/Informe%20inicial%20del%20proyecto%20AURA%202.0.md) with the system baseline, photos, measurable goals, and a proposed 12-week Gantt chart. The start date, owners, supply lead times, and detailed acceptance criteria are pending.

## 2026-11-26

- Reviewed all 132 rows of the [new Pack and Go BOM](06%20Entregables/CAD/AURA%202.0/BOM.xlsx) and added proposed English names, CAD paths, and review notes. Moved 108 CAD files into robot, conveyor, station, and shared folders. The main assembly remains at the root of the workspace.
- Verified the SHA-256 and unique filename of all 109 packaged CAD files, checked the embedded filename links, and confirmed the workspace and unique-name settings in the [Inventor project](06%20Entregables/CAD/AURA%202.0/ASSY%202.0.ipj). Opening the reorganized assembly in Inventor remains unverified.
- Abbreviated 55 proposed names in the Pack and Go BOM using `Assy`, `Lvl`, `Hop`, `S1S3`, and `Sen`.
- Renamed 82 CAD files from the current Pack and Go BOM and updated 84 CAD path cells. Kept 20 purchased files byte-for-byte intact and retained the filenames of seven CAD files without a proposed name. Inventor 2027 opened a relocated staging copy and resolved all 109 files without missing references. Verified the deployed CAD files against that copy.
- Added numeric prefixes to 27 Pack and Go workspace folders in CAD assembly order and updated 129 BOM path cells. Inventor resolved all 109 CAD documents in the prefixed staging copy. Verified all 109 CAD files byte-for-byte after deployment and resolved all 103 unique BOM paths.
- Published the [CAD component inventory](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md) for Phase 1. Reconciled 129 BOM entries with 109 CAD files and verified all file links.

## 2026-11-25

- Archived the FANUC M-6iB datasheet and mechanical unit operator’s manual under Research. The maintenance manual download returned HTTP 403, so the [[Documentación del FANUC M-6iB|reference note]] links to revision B-81545EN/04 online.

- Added English names in the `Item-Group_Part` format to all 118 line items in the [CAD BOM](06%20Entregables/CAD/Workspaces/Espacio%20de%20trabajo/BOM.xlsx). Compared the BOM with the CAD folder and marked 22 rows for review where the assembly, part identity, or supplier model needs confirmation.
- Applied the BOM Part Number verbatim to the Part segment for the 30 rows marked Purchased. Revised 28 names and verified all existing review flags.
- Shortened purchased names in the CAD BOM to the part code or a short English label where the code is missing. Used `nut` and `wshr` for standard hardware. Verified all 32 updates and preserved the existing review flags.

## 2026-11-24

- Drafted the [initial AURA 2.0 project report](06%20Entregables/Informe%20inicial%20del%20proyecto%20AURA%202.0.md) through «Descripción y desarrollo» and linked it from the AURA 2.0 index. The report flags the author name, personal responsibilities, phase dates, and milestone owners for completion.
- Adapted `Plantilla_informes.dotx` into the vault's [Markdown report template](../Plantillas/Plantilla%20de%20informes.md) and set it as the default for Markdown report requests in [AGENTS.md](../AGENTS.md).
