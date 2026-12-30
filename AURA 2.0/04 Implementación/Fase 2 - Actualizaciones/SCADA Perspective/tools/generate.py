"""Generate the editable AURA Perspective bench project with Python 3.11+."""

import argparse
import csv
import gzip
import hashlib
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

TOOLS = Path(__file__).resolve().parent
OUT = TOOLS.parent
VAULT = OUT.parents[3]
SOURCE = VAULT / "AURA 1.0/Software de la celda"
VISION = SOURCE / "SCADA Ignition/Proyecto Vision/SCADA_CELULA_FANUC_2026-12-16_1241.zip"
CSV = SOURCE / "OPC UA/CJ1M.csv"
FUXA = OUT.parent / "SCADA FUXA/AURA 2.0 - SCADA FANUC.fuxap"
BACKUP_NAME = "Ignition-DOMOOFICINA-094_Ignition-backup-maker20261224-1351.gwbk"
BACKUP_HASH = "4e3585b6f378a65cda8a4b86f2f38c92c1255b55c88aa025a651c235e4d880f9"
PROJECT = "AURA_PERSPECTIVE_DEV"
TREE = OUT / PROJECT
PROJECT_ZIP = OUT / (PROJECT + "_v0.1.zip")
TAG_EXPORT = OUT / "AURA_SIM_tags.json"
PERSPECTIVE = "com.inductiveautomation.perspective"
QUERY = "ignition/named-query/getAuditEvents"
SIM = "[AURA_SIM]"
JOURNAL = "AURA_SIM_Alarmas"
HISTORIAN = "AURA_SIM_Historia"
DATABASE = "AURA_SIM_SQLite"
COUNTERS = {
    "STAT_BLUE_CNT": ("Azules", "#1d4ed8"),
    "STAT_RED_CNT": ("Rojas", "#b91c1c"),
    "STAT_GREEN_CNT": ("Verdes", "#047857"),
}
ALARMS = {
    "SCD_EST_ALM": ("Alarma de célula", "High"),
    "SCD_EST_FAULT": ("Fallo de célula", "Critical"),
}
STATE = {
    "SCD_EST_AUT": "Automático", "SCD_EST_MAN": "Manual", "SCD_EST_RUN": "Marcha",
    "SCD_EST_STOP": "Stop", "SCD_EST_REQ_RESET": "Reset requerido",
    **{tag: data[0] for tag, data in ALARMS.items()},
}
COMMAND = {
    "SCD_CMD_MAN": "Manual", "SCD_CMD_AUT": "Automático", "SCD_CMD_START": "Start",
    "SCD_CMD_STOP": "Stop", "SCD_CMD_RESET": "Reset",
}
PAGES = {
    "/": ("Principal", "Pages/Main"),
    "/audit": ("Usuarios", "Pages/UserHistory"),
    "/alarms": ("Alarmas", "Pages/AlarmHistory"),
    "/trends": ("Tags", "Pages/TagHistory"),
    "/help": ("Información", "Pages/Help"),
}
VALVES = {
    "CV_" + str(i): tuple(f"B{1 if i < 5 else 2}_{prefix}_{i:02}" + suffix
                          for prefix, suffix in (("CV", "_MAN"), ("XH", ""), ("XL", "")))
    for i in range(1, 8)
}
EQUIPMENT = {
    "RBT_FANUC": ("Robot FANUC", "Equipment/Robot"),
    "MOTOR_1": ("Motor 1 · Servomotor Beckhoff", "Equipment/Servo"),
    "MOTOR_2": ("Motor 2 · Variador", "Equipment/VFD"),
    **{key: ("Electroválvula " + key[-1], "Equipment/Valve") for key in VALVES},
}
WINDOWS = {
    "0.MAIN": ("/", "Sinóptico, estados, contadores, mandos indicados y acceso a los diez equipos."),
    "1.HISTORY USER": ("/audit", "Tabla con filtros de usuario y fecha y consulta SQLite de banco."),
    "2.HISTORY ALARM": ("/alarms", "Journal con rango temporal y dos indicadores de alarma."),
    "3_HISTORY TAGS": ("/trends", "Power Chart con tres contadores y selección de intervalo."),
    "4.HELP": ("/help", "Información de la célula y uso del banco."),
    "5.RBT_FANUC": ("RBT_FANUC", "Listo, habilitación y cuatro trabajos con solicitado, ocupado y terminado."),
    "6.MOTOR_1": ("MOTOR_1", "Habilitación y solicitud de marcha del servo."),
    "7.MOTOR_2": ("MOTOR_2", "Habilitación y tres solicitudes de frecuencia del variador."),
    **{f"{7+i}.CV_{i}": (f"CV_{i}", "Solicitud manual y finales de carrera XH y XL.")
       for i in range(1, 8)},
}
MAPPED = {}
EXPECTED_FILES = {}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def read_csv():
    with CSV.open(encoding="utf-8-sig", newline="") as stream:
        return {row["Tag Name"]: row for row in csv.DictReader(stream)}


def project_file(path, data):
    EXPECTED_FILES[path] = data if isinstance(data, bytes) else json_bytes(data)


def resource(path, filename, data, scope="G", version=1, **attributes):
    project_file(f"{path}/{filename}", data)
    project_file(f"{path}/resource.json", {
        "scope": scope, "version": version, "restricted": False, "overridable": True,
        "files": [filename],
        # Ignition records the file modification signature when it imports or scans.
        "attributes": {"lastModification": {"actor": "external", "timestamp": "2026-12-24T00:00:00Z"},
                       **attributes},
    })


def component(kind, name, props=None, *, basis=None, children=None, bindings=None, action=None):
    item = {"type": kind, "meta": {"name": name}}
    if props is not None:
        item["props"] = props
    if basis is not None:
        item["position"] = {"basis": basis, "shrink": 0}
    if children is not None:
        item["children"] = children
    if bindings:
        item["propConfig"] = {key: {"binding": value} for key, value in bindings.items()}
    if action:
        item["events"] = {"component": {"onActionPerformed": action}}
    return item


def expression(code):
    return {"type": "expr", "config": {"expression": code}}


def label(name, text="", *, style=None, basis="auto", bindings=None):
    return component("ia.display.label", name, {"text": text, "style": {
        "whiteSpace": "normal", "overflowWrap": "anywhere", **(style or {})}},
        basis=basis, bindings=bindings)


def title(text):
    return label("Title", text, style={"fontSize": "28px", "fontWeight": 750, "color": "#13283b"})


def flex(name, children, *, row=False, basis=None, style=None):
    props = {"direction": "row" if row else "column", "style": {"gap": "10px", **(style or {})}}
    if row:
        props["wrap"] = "wrap"
    return component("ia.container.flex", name, props, basis=basis, children=children)


def view(path, children, *, params=None, width=1080, height=800, style=None):
    data = {
        "custom": {}, "params": params or {},
        "propConfig": {f"params.{key}": {"paramDirection": "input"} for key in (params or {})},
        "props": {"defaultSize": {"width": width, "height": height}},
        "root": flex("root", children, style={"padding": "16px", "overflow": "auto",
                                             "backgroundColor": "#f4f7fa", **(style or {})}),
    }
    resource(f"{PERSPECTIVE}/views/{path}", "view.json", data)


def embedded(name, path, basis):
    return component("ia.display.view", name, {"path": path}, basis=basis)


def button(name, text, action=None, basis="auto"):
    return component("ia.input.button", name, {"text": text, "style": {"minHeight": "34px",
                     "classes": "equipment" if action and action["type"] == "popup" else "navigation"}},
                     basis=basis, action=action)


def popup(key, text=None):
    name, path = EQUIPMENT[key]
    config = {"type": "open", "id": key, "title": name, "viewPath": path,
              "draggable": True, "resizable": True, "showCloseIcon": True,
              "modal": False, "overlayDismiss": False, "viewportBound": True}
    if key in VALVES:
        config["viewParams"] = {"valveId": key}
    return button(key, text or name, {"type": "popup", "scope": "C", "config": config})


def signal(tag, caption, where, *, number=False, command=False, paths=None, compact=False):
    for name in paths.values() if paths else [tag]:
        MAPPED.setdefault(name, set()).add(where)
    active, idle = ("Solicitado", "Sin solicitud") if command else ("Activo", "Inactivo")
    if paths:
        choices = ", ".join(f'"{key}", "{SIM}{name}"' for key, name in paths.items())
        tag_path = f'case({{view.params.valveId}}, {choices}, "")'
        config = {"mode": "expression", "tagPath": tag_path, "fallbackDelay": 2.5}
    else:
        config = {"mode": "direct", "tagPath": SIM + tag, "fallbackDelay": 2.5}
    value = 'unicode(value) + u" piezas"' if number else f'u"{active}" if value else u"{idle}"'
    transform = (
        f'\tif not quality.isGood() or value is None:\n'
        f'\t\treturn u"{caption} · Sin comunicación"\n'
        f'\treturn u"{caption} · " + ({value})'
    )
    binding = {"type": "tag", "config": config, "transforms": [{"type": "script", "code": transform}]}
    accent = COUNTERS[tag][1] if number else "#2b4257"
    return label(tag, caption + " · Sin comunicación",
                 style={"color": accent, "classes": "signal", "fontSize": "12px" if compact else "14px"},
                 basis="auto" if compact else "36px", bindings={"props.text": binding})


def on_map(node, x, y, width, height):
    node["position"] = {"x": x, "y": y, "width": width, "height": height}
    return node


def draw_cell():
    where = "Pages/Main"
    steel = {"backgroundColor": "#cbd8e3", "border": "2px solid #698096", "borderRadius": "8px",
             "fontWeight": 700, "textAlign": "center", "color": "#13283b"}
    layout = [
        on_map(label("Belt1", "", style=steel), .025, .04, .20, .92),
        on_map(label("Belt1Title", "BANDA 1", style={"fontWeight": 700, "textAlign": "center"}),
               .045, .06, .16, .15),
        on_map(label("Belt2", "BANDA 2", style=steel), .225, .04, .75, .16),
        on_map(popup("MOTOR_1", "Servo B1"), .258, .60, .15, .12),
        on_map(popup("MOTOR_2", "Variador B2"), .81, .23, .165, .12),
        on_map(popup("RBT_FANUC", "Robot FANUC"), .53, .58, .25, .16),
        on_map(signal("B1_SER_01_ENA_MAN", "Servo B1", where, command=True, compact=True),
               .258, .73, .22, .10),
        on_map(signal("B2_VFD_01_EN_MAN", "Variador B2", where, command=True, compact=True),
               .76, .36, .215, .10),
        on_map(signal("RB_ROB_01_RDY", "Robot listo", where, compact=True), .53, .76, .25, .10),
    ]
    for i, key in enumerate(VALVES):
        if i < 4:
            layout.append(on_map(popup(key, key), .046, .245 + i * .16, .155, .11))
        else:
            layout.append(on_map(popup(key, key), .26 + (i - 4) * .17, .24, .145, .11))
    return component("ia.container.coord", "Cell", {"mode": "percent",
                     "style": {"backgroundColor": "#e6eef4", "borderRadius": "12px"}},
                     basis="340px", children=layout)


def build_views():
    nav_items = [
        button("Nav" + path.replace("/", "_"), caption,
               {"type": "nav", "scope": "C", "config": {"page": path, "newTab": False}})
        for path, (caption, _) in PAGES.items()
    ]
    view("Shared/Navigation", [flex("Links", nav_items, row=True)], height=70,
         style={"padding": "0", "overflow": "visible", "backgroundColor": "#13283b"})
    view("Shared/Header", [
        flex("Identity", [
            label("Brand", "Célula FANUC · SICMA21", style={
                  "color": "#ffffff", "fontSize": "20px", "fontWeight": 750}),
            label("Mode", "SIMULACIÓN · Solo lectura", style={
                  "color": "#13283b", "backgroundColor": "#fedc8a", "borderRadius": "5px",
                  "padding": "4px 10px", "fontWeight": 700}),
        ], row=True),
        embedded("Navigation", "Shared/Navigation", "44px"),
    ], height=112, style={"backgroundColor": "#13283b"})

    where = "Pages/Main"
    counters = [signal(name, label_text, where, number=True)
                for name, (label_text, _) in COUNTERS.items()]
    state = [signal(name, caption, where) for name, caption in STATE.items()]
    bands = []
    for band, limits in ((1, range(1, 5)), (2, range(5, 8))):
        sensors = [f"B{band}_ZS_{i:02}" for i in (range(1, 7) if band == 1 else range(7, 11))]
        if band == 1:
            sensors.extend(["B1_LS_02", "B1_LS_04"])
        entries = [signal(name, name.split("_", 1)[1], where) for name in sensors]
        for i in limits:
            _, xh, xl = VALVES[f"CV_{i}"]
            entries.extend([signal(xh, f"CV_{i} · XH", where), signal(xl, f"CV_{i} · XL", where)])
        bands.extend([label(f"Band{band}Title", f"Sensores de banda {band}", style={"fontWeight": 700}),
                      flex(f"Band{band}Sensors", entries, row=True)])
    view(where, [
        title("Supervisión de la célula"), flex("Counters", counters, row=True),
        draw_cell(), label("StateTitle", "Estados de la célula", style={"fontWeight": 700}),
        flex("State", state, row=True), *bands,
        label("CommandTitle", "Mandos originales · Solo lectura", style={"fontWeight": 700}),
        flex("Commands", [signal(k, v, where, command=True) for k, v in COMMAND.items()], row=True),
    ])

    where = "Equipment/Robot"
    jobs = []
    for i in range(1, 5):
        jobs.extend([
            label(f"Job{i}", f"Trabajo {i}", style={"fontWeight": 700}),
            flex(f"Signals{i}", [
                signal(f"RB_ROB_01_RT{i}_MAN", "Solicitud", where, command=True),
                signal(f"RB_ROB_01_B{i}", "Ocupado", where),
                signal(f"RB_ROB_01_D{i}", "Terminado", where),
            ], row=True),
        ])
    view(where, [
        label("Mode", "SIMULACIÓN · Solo lectura"),
        signal("RB_ROB_01_RDY", "Robot listo", where),
        signal("RB_ROB_01_ENA_MAN", "Habilitación manual", where, command=True), *jobs,
    ], width=480, height=550)

    where = "Equipment/Servo"
    view(where, [
        label("Mode", "SIMULACIÓN · Solo lectura"),
        signal("B1_SER_01_ENA_MAN", "Habilitación manual", where, command=True),
        signal("B1_SER_01_STR_MAN", "Solicitud de marcha", where, command=True),
    ], width=420, height=210)
    where = "Equipment/VFD"
    view(where, [
        label("Mode", "SIMULACIÓN · Solo lectura"),
        signal("B2_VFD_01_EN_MAN", "Habilitación manual", where, command=True),
        *[signal(f"B2_VFD_01_F{i}_MAN", f"Frecuencia {i}", where, command=True) for i in range(1, 4)],
    ], width=420, height=290)
    where = "Equipment/Valve"
    view(where, [
        label("Mode", "SIMULACIÓN · Solo lectura"),
        *[signal(col, caption, where, command=i == 0,
                 paths={key: tags[i] for key, tags in VALVES.items()})
          for i, (col, caption) in enumerate(
              (("Manual", "Mando manual"), ("XH", "Final XH"), ("XL", "Final XL")))],
    ], params={"valveId": ""}, width=420, height=240)

    filters = flex("Filter", [
        label("ActorCaption", "Usuario"),
        component("ia.input.dropdown", "Actor", {"value": "", "options": [
            {"label": "Todos", "value": ""}, {"label": "sim_operador", "value": "sim_operador"},
            {"label": "sim_mantenimiento", "value": "sim_mantenimiento"}]}, basis="190px"),
        label("FromCaption", "Desde"),
        component("ia.input.date-time-input", "From", {"value": None, "format": "DD/MM/YYYY HH:mm", "placeholder": "Sin límite inicial"},
                  basis="185px"),
        label("ThroughCaption", "Hasta"),
        component("ia.input.date-time-input", "Through", {"value": None, "format": "DD/MM/YYYY HH:mm", "placeholder": "Sin límite final"},
                  basis="185px"),
    ], row=True)
    view("Pages/UserHistory", [
        title("Auditoría de usuarios"),
        label("Provenance", "Datos de prueba. Filtros en hora de Madrid y filas en UTC. Se requiere AURA_SIM_SQLite."),
        filters,
        component("ia.display.table", "Audit", {"data": []}, basis="460px", bindings={
            "props.data": {"type": "query", "config": {
                "queryPath": "getAuditEvents", "returnFormat": "dataset", "parameters": {
                    "usuario": '{../Filter/Actor.props.value}',
                    "fechaInicio": 'if(isNull({../Filter/From.props.value}), null, '
                                   'toMillis({../Filter/From.props.value}))',
                    "fechaFin": 'if(isNull({../Filter/Through.props.value}), null, '
                                'toMillis({../Filter/Through.props.value}))',
                },
            }},
        }),
    ])

    view("Pages/AlarmHistory", [
        title("Histórico de alarmas"),
        label("Provenance", "Eventos de simulación. Se requiere el diario AURA_SIM_Alarmas."),
        flex("Current", [signal(name, caption, "Pages/AlarmHistory")
                        for name, (caption, _) in ALARMS.items()], row=True),
        component("ia.display.alarmjournaltable", "Journal",
                  {"name": JOURNAL, "filter": {"conditions": {"source": "prov:AURA_SIM:/tag:*"}}}, basis="510px"),
    ])

    view("Pages/TagHistory", [
        title("Histórico de contadores"),
        label("Provenance", "Muestras de simulación. La gráfica se llena al registrar cambios en AURA_SIM_Historia."),
        component("ia.chart.powerchart", "Chart", {
            "config": {"visibility": {"showTagBrowser": False}},
            "pens": [
                {"name": caption, "enabled": True, "visible": True, "selectable": True, "axis": "",
                 "plot": 0, "data": {"source": SIM + tag, "aggregateMode": "LastValue"},
                 "display": {"breakLine": True, "styles": {"normal": {"stroke": {
                     "color": color, "width": 2, "opacity": 1}}}}}
                for tag, (caption, color) in COUNTERS.items()
            ],
        }, basis="535px"),
    ])
    view("Pages/Help", [
        title("Información de la célula"),
        label("Project", "Puesta a punto de una célula industrial FANUC · SICMA21"),
        label("Author", "Proyecto original de Andrés Mauricio Villegas Zapata."),
        label("Process", "Dos bandas transportan piezas para su detección, inspección y clasificación con el robot."),
        label("Operate", "Desde Principal, selecciona el robot, un motor o una electroválvula en el sinóptico."),
        label("Quality", "«Sin comunicación» indica que el valor del banco aún no se puede confirmar."),
        label("Simulation", "Las solicitudes y estados son datos de banco. Las maniobras están deshabilitadas."),
    ])


def build_project(backup):
    EXPECTED_FILES.clear()
    MAPPED.clear()
    project_file("project.json", {"title": PROJECT, "description": "Célula FANUC · Banco de simulación",
                                  "enabled": True, "inheritable": False, "parent": ""})
    dock = {"anchor": "fixed", "autoBreakpoint": 480, "content": "push", "handle": "hide",
            "iconUrl": "", "id": "AURAHeader", "modal": False, "resizable": False,
            "show": "visible", "size": 115, "viewParams": {}, "viewPath": "Shared/Header"}
    resource(f"{PERSPECTIVE}/page-config", "config.json",
             {"pages": {url: {"title": caption, "viewPath": path, "docks": {"top": [dock]}}
                        for url, (caption, path) in PAGES.items()},
              "sharedDocks": {"cornerPriority": "top-bottom"}})
    with ZipFile(VISION) as archive:
        session = json.loads(archive.read(f"{PERSPECTIVE}/session-props/props.json"))
    session["props"].pop("address", None)
    resource(f"{PERSPECTIVE}/session-props", "props.json", session)
    for name, style in {
        "signal": {"padding": "6px 9px", "backgroundColor": "#ffffff",
                   "border": "1px solid #96aabd", "borderRadius": "6px"},
        "equipment": {"backgroundColor": "#19536e", "color": "#ffffff", "fontWeight": 650},
        "navigation": {"backgroundColor": "#294759", "color": "#ffffff"},
    }.items():
        resource(f"{PERSPECTIVE}/style-classes/{name}", "style.json", {"base": {"style": style}})

    resource(QUERY, "query.sql", (TOOLS / "getAuditEvents.sim.sql").read_bytes(),
             scope="DG", version=2, type="Query", enabled=True, database=DATABASE,
             useMaxReturnSize=True, maxReturnSize=500, autoBatchEnabled=False,
             fallbackEnabled=False, fallbackValue="", cacheEnabled=False, cacheAmount=1,
             cacheUnit="SEC", permissions=[{"zone": "", "role": ""}],
             parameters=[{"type": "Parameter", "identifier": key, "sqlType": sql_type}
                         for key, sql_type in (("usuario", 12), ("fechaInicio", -5), ("fechaFin", -5))])
    build_views()

    inventory = read_csv()
    by_tag = inventory_report(backup, inventory)
    assert len(inventory) == 103 and set(MAPPED) == set(by_tag), (set(by_tag) - MAPPED.keys(), MAPPED.keys() - by_tag.keys())
    tags = []
    for name, row in inventory.items():
        word = row["Data Type"] == "Word"
        tag = {"name": name, "tagType": "AtomicTag", "valueSource": "memory",
               "dataType": "Int4" if word else "Boolean", "value": 0 if word else False}
        if name in COUNTERS:
            tag.update(historyEnabled=True, historyProvider=HISTORIAN,
                       historicalDeadband=0.0, historicalDeadbandStyle="Discrete")
        if name in ALARMS:
            caption, priority = ALARMS[name]
            tag["alarms"] = [{"name": "SIM_" + name, "mode": "WhenTrue", "ackMode": "Auto", "shelvingAllowed": False,
                            "priority": priority, "displayPath": "AURA_SIM/" + caption}]
        tags.append(tag)
    TAG_EXPORT.write_bytes(json_bytes({"tags": tags}))
    with (OUT / "tag-mapping.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Tag original", "Dirección CJ1M", "Tipo KepServerEX", "Acceso original",
                         "Tipo Ignition", "Ruta de simulación", "Ruta futura prevista",
                         "Unidad", "Función", "Ventanas Vision", "Vista Perspective",
                         "Histórico/alarma", "Verificación"])
        for name, row in inventory.items():
            found = name in MAPPED
            features = HISTORIAN if name in COUNTERS else JOURNAL if name in ALARMS else ""
            role = ("Contador" if name in COUNTERS else "Solicitud mostrada en lectura"
                    if name in COMMAND or name.endswith("_MAN") else "Estado o sensor")
            writer.writerow([
                name, row["Address"], row["Data Type"], row["Client Access"],
                "Int4" if name in COUNTERS else "Boolean", SIM + name,
                "[Sicma21_TagsProvider]" + name + " (candidata)",
                "piezas" if name in COUNTERS else row["Eng Units"], role if found else "Reserva de inventario",
                " | ".join(by_tag.get(name, [])), " | ".join(sorted(MAPPED.get(name, []))),
                features, "Referencia explícita y destino estático" if found else "Solo CSV; sin destino Vision confirmado",
            ])

    extra = {f.relative_to(TREE).as_posix() for f in TREE.rglob("*") if f.is_file()} - EXPECTED_FILES.keys()
    if extra:
        raise ValueError(f"El árbol tiene archivos ajenos al generador: {sorted(extra)}")
    for path, data in EXPECTED_FILES.items():
        target = TREE / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    with ZipFile(PROJECT_ZIP, "w", compression=ZIP_DEFLATED) as archive:
        for path, data in sorted(EXPECTED_FILES.items(), key=lambda item: (item[0] != "project.json", item[0])):
            archive.writestr(ZipInfo(path, (2026, 12, 24, 0, 0, 0)), data, compress_type=ZIP_DEFLATED)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory_report(backup, inventory):
    title_text = [
        "# Inventario y contraste de las fuentes Vision", "",
        "Se buscaron referencias y clases en cadenas GZIP. La revisión de eventos, permisos y vínculos completos queda pendiente en Designer.",
        "", "## Archivos de origen", "",
        f"- ZIP Vision, SHA-256 `{digest(VISION.read_bytes())}`.",
        f"- CJ1M.csv, SHA-256 `{digest(CSV.read_bytes())}`.",
        f"- Copia FUXA, SHA-256 `{digest(FUXA.read_bytes())}`.", "",
    ]
    by_tag = {}
    sections = []
    with ZipFile(VISION) as original:
        files = {f for f in original.namelist() if not f.endswith("/")}
        folder = VISION.with_suffix("")
        copy_delta = [f for f in sorted(files)
                      if not (folder / f).is_file() or original.read(f) != (folder / f).read_bytes()]
        title_text.extend([f"- ZIP y carpeta extraída. {len(files)} archivos evaluados, "
                           f"{len(copy_delta)} diferencias de contenido."])
        if copy_delta:
            title_text.extend(f"  - {f}" for f in copy_delta)
        if backup:
            backup_bytes = backup.read_bytes()
            if len(backup_bytes) != 13_022_967 or digest(backup_bytes) != BACKUP_HASH:
                raise ValueError("El respaldo no coincide con la identidad documentada.")
            title_text.extend([f"- Respaldo Gateway, SHA-256 `{BACKUP_HASH}`.", ""])
            prefix = "projects/AURA/"
            with ZipFile(backup) as archived:
                archived_files = {f.removeprefix(prefix) for f in archived.namelist()
                                  if f.startswith(prefix) and not f.endswith("/")}
                difference = [f for f in sorted(files & archived_files)
                              if original.read(f) != archived.read(prefix + f)]
                title_text.extend([
                    f"Vision y AURA del respaldo comparten {len(files & archived_files)} rutas. "
                    f"{len(difference)} archivos difieren. "
                    f"{len(files - archived_files)} son exclusivos del ZIP y "
                    f"{len(archived_files - files)} del respaldo.", "",
                ])
                explanations = {
                    "com.inductiveautomation.vision/windows/0.MAIN/resource.json":
                        "Manifiesto de Vision. El binario y la miniatura tienen contenido idéntico.",
                    "ignition/global-props/data.bin":
                        "Configuración global binaria. Se deja fuera del proyecto de banco.",
                    "ignition/global-props/resource.json":
                        "Manifiesto de configuración global. Se deja fuera del proyecto de banco.",
                    "project.json": "Se genera un manifiesto nuevo con la identidad del banco.",
                }
                title_text.extend(f"- `{f}`. {explanations.get(f, 'Diferencia por revisar.')}"
                                  for f in difference)
                title_text.extend(f"- Solo en el ZIP original. `{f}`" for f in sorted(files - archived_files))
                title_text.extend(f"- Solo en el respaldo. `{f}`" for f in sorted(archived_files - files))
        else:
            title_text.append("- Contraste con el respaldo pendiente en esta ejecución.")
        windows = {Path(p).parent.name: p for p in files if p.endswith("/window.bin")}
        assert windows.keys() == WINDOWS.keys()
        fuxa_views = {v["name"] for v in json.loads(FUXA.read_bytes())["hmi"]["views"]}
        assert fuxa_views == WINDOWS.keys()
        for name, (destination, behavior) in WINDOWS.items():
            path = windows[name]
            data = gzip.decompress(original.read(path))
            thumbnail = original.read(path.removesuffix("window.bin") + "thumbnail.png")
            tags = sorted({s.decode() for s in re.findall(
                rb"\[(?:default|Sicma21_TagsProvider)\]([A-Za-z0-9_]+)", data)})
            assert set(tags) <= inventory.keys()
            for tag in tags:
                by_tag.setdefault(tag, []).append(name)
            classes = sorted({item.decode().rsplit(".", 1)[-1] for item in re.findall(
                rb"com\.inductiveautomation\.[A-Za-z0-9_.$]+", data)
                              if b"components." in item and b"$" not in item})
            actions = sorted({s.decode() for s in re.findall(rb"system\.(?:nav|tag)\.[A-Za-z]+", data)})
            refs = sorted({s.decode() for s in re.findall(
                rb"(?:Images/|Builtin/)[a-zA-Z0-9._/-]+|\[client\][a-zA-Z0-9_./]+|"
                rb"getAuditEvents|Alarmas_SICMA21|Historian_Sicma21", data, re.IGNORECASE)})
            unqualified = sorted({s.decode() for s in re.findall(rb"[A-Za-z][A-Za-z0-9_]{3,}", data)
                                  if s.decode() in inventory} - set(tags))
            sections.extend([
                f"### {name}", "", f"- Destino `{destination}`. {behavior}",
                "- Confianza alta en nombres, destino y vínculos explícitos. "
                "La semántica y las precondiciones de los mandos requieren revisión en Designer.",
                f"- Binario `{digest(original.read(path))}`. Miniatura `{digest(thumbnail)}`.",
                f"- Tags explícitos ({len(tags)}). " + (", ".join(tags) or "Sin coincidencias."),
                "- Otros nombres del CSV recuperados. " + (", ".join(unqualified) or "Sin coincidencias."),
                "- Clases Vision. " + (", ".join(classes) or "Sin coincidencias."),
                "- Eventos por cadenas. " + (", ".join(actions) or "Sin coincidencias."),
                "- Imágenes, perfiles, consultas y tags de cliente por cadenas. "
                + (", ".join(refs) or "Sin coincidencias."), "",
            ])
    (OUT / "Inventario de fuentes Vision.md").write_text(
        "\n".join(title_text + ["", "## Correspondencia por ventana", "",
                                f"Se recuperaron {len(by_tag)} tags distintos y se cotejaron 15 nombres con FUXA.", ""]
                  + sections), encoding="utf-8")
    return by_tag


def create_audit_db(path):
    # Exclusive creation preserves any database already at the supplied path.
    with path.open("xb"):
        pass
    try:
        with closing(sqlite3.connect(path)) as database:
            database.executescript((TOOLS / "audit-fixture.sql").read_text(encoding="utf-8"))
    except sqlite3.Error:
        path.unlink()
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backup", type=Path, help="Respaldo original opcional para revisar en solo lectura.")
    parser.add_argument("--audit-db", type=Path, help="Crear únicamente un archivo SQLite de prueba nuevo.")
    options = parser.parse_args()
    if options.audit_db:
        create_audit_db(options.audit_db)
    else:
        build_project(options.backup)
        print(f"{PROJECT_ZIP.name}: {len(EXPECTED_FILES)} archivos generados.")


if __name__ == "__main__":
    main()

