# AURA 2.0 work log

Track commissioning actions in the [Phase 1 task list](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md).

## 2026-12-18

- Reviewed the photos and the incomplete 90° turn documented in [finding D-03](00%20Diagn%C3%B3stico/Informe%20inicial%20de%20la%20celda.md#D-03%20%E2%80%94%20Estaci%C3%B3n%20de%20giro). The [CAD inventory](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md) lists a Festo DRVS-16-90-P. A magnetic gripper quotation should specify the holding force and slip resistance on the actual part. The installed actuator, working pressure, and cause of the incomplete turn remain unverified.
- The user reported that the DIY suction cup grips poorly and may have been added after the thesis presentation. They proposed replacing the rotating side plates with a shaft-mounted holding magnet and fitting steel inserts into the approximately 50 g PLA cube. Shortlisted the Hyab 71-1212-24-JS (24 V DC, Ø12 mm, 10 N catalog pull) for a prototype and the Ø15 mm, 20 N 71-1515-24-JS as a second quote option. [Hyab catalog](https://hyab.com/catproduct.php?cat=Elektromagnet+cylinder&id=11736&lang=en)
- Documented the shaft-mounted electromagnet proposal in the [conveyor 1 turning station design note](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Propuesta%20de%20electroim%C3%A1n%20para%20la%20estaci%C3%B3n%20de%20giro%20de%20la%20banda%201.md), with a prototype materials list and acceptance checks. Catalog data was reviewed. Fit, grip and release still require a test on the cell.
- [ ] Measure shaft-to-cube clearance, verify positioning after removal of the rotating side plates, and test 90° rotation and release with a flush steel insert. Confirm belt support, resistance to angular slip, and release at the maximum operating cycle rate. The installed geometry and the two candidates' performance remain unverified.

## 2026-12-17

- Compared Ignition Trial with four locally hosted alternatives in the [SCADA software comparison](02%20Investigaci%C3%B3n/Comparativa%20de%20software%20SCADA%20para%20AURA%202.0.md). Shortlisted FUXA and Rapid SCADA Community. The documented OMRON path depends on KepServerEX. The installed license, planned Siemens CPU, and live compatibility remain unverified.
- [ ] Pilot FUXA with the three color counters and two alarms, then verify acquisition continuity and a data export for InduBrainAI.

## 2026-12-16

- Reviewed the original Ignition project documentation, SQLite connection, historian, alarm journal, and available archives. Added the [Phase 3 data access plan](04%20Implementaci%C3%B3n/Fase%203%20-%20InduBrainAI/Plan%20de%20acceso%20a%20datos%20de%20AURA%20para%20InduBrainAI.md) and linked it in the AURA 2.0 index. The live Gateway, SQLite file, and historical coverage remain unverified.
- [ ] Locate the original PC Station or its backup and confirm whether a real session of counters and alarms can be recovered for the read-only pilot.

## 2026-12-10

- Updated the [CAD component inventory](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/Componentes.md) to the deployed SOLIDWORKS package. Reconciled 193 BOM rows with 137 CAD files, added four CAD files outside the BOM, and verified all 141 CAD links.

- Applied all 137 unique SOLIDWORKS BOM destination paths and renamed 97 files. Preserved all 25 identified purchased filenames. SOLIDWORKS opened the deployed main assembly with zero errors or warnings and resolved 267 occurrences across 138 referenced CAD documents.

- Updated the 193 SOLIDWORKS BOM name and path proposals using the read-only FeatureManager folder tree. Preserved purchased filenames and checked all 141 CAD files against their original paths and checksums.

- Added the Fujinon lens reuse check to the [camera comparison report](Comparativa%20de%20cámaras%20para%20AURA%202.0.md), including the field-of-view estimates at 250 mm and the clearance required for the recommended 8 mm lens. Updated the AURA 2.0 index link.

- Checked reuse of the two user-identified Fujinon HF16HA-1B lenses (16 mm, f/1.4, C-mount). They fit the C-mount Daheng MER2-160-75GC-P and Basler a2A1920-51gcBAS mechanically. At a nominal 250 mm working distance, their estimated fields are 73 × 55 mm and 97 × 61 mm respectively. Full 100 × 100 mm coverage requires a wider lens at each station. The estimates have not been checked on the cell.

- Added proposed names, destination paths, and review notes to all 193 rows of the SOLIDWORKS Pack and Go BOM.

- Drafted the [SOLIDWORKS Pack and Go naming and folder proposal](06%20Entregables/CAD/Propuesta%20de%20organizaci%C3%B3n%20del%20CAD%20en%20SOLIDWORKS.md). Matched 193 BOM rows to 137 CAD files and flagged four CAD files outside the BOM. The package was left unchanged.

## 2026-12-07

- Wrote a [speaking script for the December 11 meeting](reunión%20del%2011%20de%20diciembre%20de%202026.md) with project context and three decisions for attendees.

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
