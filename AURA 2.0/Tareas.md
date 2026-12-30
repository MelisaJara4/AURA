# AURA 2.0 work log

Track commissioning actions in the [Phase 1 task list](04%20Implementaci%C3%B3n/Fase%201%20-%20Puesta%20a%20punto/tareas%20de%20fase.md).

## 2026-12-30

- Wrote the root [README](../README.md) with an overview of the SICMA21 training cell, the original project, and the three modernization phases.

- Moved the virtual-machine files into [Cell software](../AURA%201.0/Index.md#Cell%20software) and added usage notes for the PLC, robot, OPC UA, Ignition and cell backups. Verified 91 files by SHA-256 after moving them. Two editable CX-Programmer projects are present. The version installed on the PLC remains unverified.

- Updated the [AURA 1.0 index](../AURA%201.0/Index.md), the [AURA 2.0 index](%C3%8Dndice%20AURA%202.0.md), and the [vault homepage](../Inicio%20-%20AURA.md). Repaired links to archived documents and added the original SCADA sources and Perspective test status. The Perspective test note records that all 103 simulation tags were verified on 8090 after the earlier check. Installation and rendering of v0.2.2 on that Gateway remain pending.

## 2026-12-29

- Prepared and statically validated Perspective v0.2.2, aligning the process overview with the original P&ID: orthogonal conveyors, seven cylinder/valve stations, two hoppers, the FANUC work zone, and 28 quality-aware sensor indicators. Preserved v0.2.1, all ten equipment popups, and all 103 tag references. Runtime import/rendering on 8090 remains pending.

- Confirmed the designated AURA Gateway at `http://localhost:8090` responds and the simulation export contains 103 memory tags (100 Boolean, 3 Int4). The open Designer was identified as AURA_V021, but desktop-control approval timed out; the Gateway REST API returned HTTP 401 without authentication. No tags were imported and no Gateway configuration was changed. The import into the root of `[AURA_SIM]` remains pending.

## 2026-12-28

- Published the [one-page camera communications summary](06%20Entregables/Resumen%20de%20comunicaciones%20de%20las%20c%C3%A1maras%20AURA%202.0%20v2.4.pdf) with an illustrated connection diagram based on map v2.4 and added the [editable Word version](06%20Entregables/Resumen%20de%20comunicaciones%20de%20las%20c%C3%A1maras%20AURA%202.0%20v2.4.docx).

- Documented why the proposed vision subnet and address suffixes were chosen in the [camera communications map](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md) and its visual. Subnet and IP availability still need to be verified on site.

- Recorded the decision to retain the OMRON CJ1M-CPU21 for Phase 2. Checked the documented Toolbus and KepServerEX route and revised the camera map and quotation to use four vision Ethernet cables plus an optional OT patch cable. The live OPC UA endpoint, license and inspection exchange still require verification.

- Replaced the vision switch model in the communications map and quotation with minimum Gigabit RJ45 and IEEE 802.3af requirements. Verified the three-port PoE budget calculation. Switch pricing and simultaneous capture tests are pending.

- Recorded the selection of three Basler a2A1920-51gcBAS cameras in the [communications map](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md) and [quotation v2.0](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/COTIZACION%20v2.0.md). Verified the documented Gigabit RJ45 and IEEE 802.3af interfaces, typical PoE draw and list price. Live power, link speed and capture timing remain unverified.

- Created [Perspective v0.2](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Perspective%20v0.2%20-%20Dise%C3%B1o%20y%20pruebas.md) as a separate editable project and ZIP with redesigned navigation, overview, equipment details and history pages, plus diagnostics for all 103 simulated tags. Preserved v0.1 and validated 37 files, 18 manifests, six pages, ten popup targets, and 289 transforms. Verified the test Gateway on 8089; local-file browser permission blocked import.

- Tested the user-imported `AURA_PERSPECTIVE 2` on port 8089: 6/6 pages and 10/10 equipment popups opened; identified collapsed Flex groups, empty `AURA_SIM` tag provider, missing chart data and a Named Query parameter-type exception. Verified the SQLite fixture contains four rows. Generated v0.2.1 with layout, query and alarm-filter corrections; preserved v0.1 and v0.2.

- Validated the imported v0.2.1 on 8089: 6/6 pages, 10/10 equipment popups, readable cards and process diagram, four SQLite audit records. The user had opened the previous project URL; provided the corrected session URL.

- Created the standard `AURA_SIM` provider on the newly designated AURA Gateway (8090). Verified `AURA_V021` responds and isolated the new provider from the existing default and System providers. Designer access approval timed out; no tags imported yet.

- [x] Imported the 103 memory tags from `AURA_SIM_tags.json` into the root of `[AURA_SIM]` using Advanced Tag Import in the AURA_V021 Designer on the designated AURA Gateway (`Ignition-Domo-096`, port 8090). Read-only Designer verification: 103 expected and 103 actual atomic tags, no missing names, 103/103 good quality, and 103/103 initial values matching the source. No project edits or writes to PLCs were performed. Ports 8088 and 8089 were not changed.
- [ ] Configure and validate the local historian, alarm journal and audit data on port 8090; these resources and live PLC communication remain unverified.

## 2026-12-24

- Built and statically verified the [Perspective v0.1 bench package](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Instrucciones%20de%20importaci%C3%B3n%20y%20pruebas.md). Checked 35 ZIP files, all 103 memory tags, 68 Vision tag references, five pages, ten popup instances and ten SQLite audit scenarios. Gateway import, Designer rendering, and runtime data tests are deferred at the user's request.

- Updated the [Vision to Perspective migration plan](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Plan%20de%20migraci%C3%B3n%20del%20SCADA%20de%20Vision%20a%20Perspective.md) with an autonomous Codex implementation brief for Maker 8.3.11, the supplied backup identity, native sample schema reference, reproducible deliverables, safety constraints, static/runtime verification gates and licensing caveat. The backup contains all 15 Vision windows but no Perspective views; enumerated Gateway profiles are sample profiles. No migration or Gateway changes were performed.

- Prepared the [Vision to Perspective migration plan](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20Perspective/Plan%20de%20migraci%C3%B3n%20del%20SCADA%20de%20Vision%20a%20Perspective.md). Inspected 15 compressed Vision window resources, matched 68 explicit tag names against 103 KepServerEX entries, identified reusable queries and profiles, and proposed five pages plus four parameterized equipment views. Gateway version, runtime behavior, historical data and live commissioning remain unverified.

- [ ] When requested, import the Perspective package into a licensed, isolated Ignition Gateway and complete the session tests. Recover the original SICMA21 tag export, profiles, roles and historical data for a later parity check.

- Created the [AURA homepage](../Inicio%20-%20AURA.md) with active tasks grouped by source, recent edits, and shortcuts to the project’s main work areas. Added a daily-note template and configured the vault’s bookmark and template folder.

## 2026-12-22

- Built the [FUXA migration copy](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/SCADA%20FUXA/Migraci%C3%B3n%20del%20SCADA%20a%20FUXA.md) with 103 local CJ1M tags and 15 recreated Vision screens. Verified the tag mapping, SVG view structure, navigation references, and a round-trip through the FUXA project store. Tested counter samples and both alarm lifecycles in the isolated FUXA engine. Viewer rendering, live OPC UA mapping, historical data recovery, and equipment commands remain pending.

- Verified the Ignition project ZIP against its extracted copy and identified 15 Vision windows, a startup script, and an audit query. Confirmed 103 entries in the separate KepServerEX CSV. Updated the [SCADA software comparison](02%20Investigaci%C3%B3n/Comparativa%20de%20software%20SCADA%20para%20AURA%202.0.md#Importaci%C3%B3n%20del%20proyecto%20SCADA%20CELULA%20SICMA21) with native import, partial reuse, and migration service options. Gateway configuration, operational history, education license eligibility, and live import remain unverified.

## 2026-12-18

- Selected a Teltonika TSW100 kit with EU power supply for the pilot and added its port assignments, six Cat 6A cable runs, and a two-subnet IP plan to the [camera communication map](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md). Prepared [quotation v2.0](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/COTIZACION%20v2.0.md) with public reference prices. Cable lengths, live OT port availability and IP assignments remain unverified.
- Drafted the [camera communication map](04%20Implementaci%C3%B3n/Fase%202%20-%20Actualizaciones/Mapa%20de%20comunicaciones%20de%20las%20c%C3%A1maras.md) for stations 2, 4 and 7. Checked the station assignments and manufacturer documentation for GigE PoE, triggering and the proposed Siemens data exchange.
- [ ] Validate the camera network on one station and then all three. Confirm the PLC model, switches, ports, IPs, trigger timing and behavior when a camera or the vision PC loses communication.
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
