"""Verify the AURA simulation package without starting Ignition or a Gateway."""

import ast
import csv
import gzip
import json
import re
import sqlite3
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from generate import (ALARMS, BACKUP_HASH, COUNTERS, CSV, DATABASE, EQUIPMENT,
                      HISTORIAN, JOURNAL, OUT, PAGES, PERSPECTIVE, PROJECT, PROJECT_ZIP,
                      QUERY, SIM, TAG_EXPORT, TOOLS, TREE, VALVES, VISION, WINDOWS)

DEFAULT_SAMPLE = Path("C:/Program Files/Inductive Automation/Ignition/data/projects/samplequickstart")


def parse(data):
    def no_duplicate_keys(pairs):
        result = dict(pairs)
        assert len(result) == len(pairs), f"Claves JSON duplicadas: {pairs}"
        return result

    return json.loads(data, object_pairs_hook=no_duplicate_keys)


def verify_package():
    with ZipFile(PROJECT_ZIP) as archive, ZipFile(VISION) as known_export:
        assert archive.testzip() is None
        original_layout = set(known_export.namelist())
        assert "project.json" in original_layout
        assert f"{PERSPECTIVE}/page-config/resource.json" in original_layout
        names = archive.namelist()
        assert len(names) == len(set(names)) and names[0] == "project.json"
        files = {path.relative_to(TREE).as_posix() for path in TREE.rglob("*") if path.is_file()}
        assert set(names) == files
        for name in names:
            assert not name.startswith("/") and not {"..", ""} & set(name.split("/"))
            assert "\\" not in name
            assert archive.read(name) == (TREE / name).read_bytes()
    data = {rel: parse((TREE / rel).read_bytes()) for rel in files if rel.endswith(".json")}
    assert data["project.json"]["title"] == PROJECT and data["project.json"]["parent"] == ""
    listed = {"project.json"}
    manifest_count = 0
    for name, metadata in data.items():
        if not name.endswith("/resource.json"):
            continue
        manifest_count += 1
        assert set(metadata) == {"scope", "version", "restricted", "overridable", "files", "attributes"}
        contents = metadata["files"]
        assert contents and len(contents) == len(set(contents))
        assert not any("/" in item or "\\" in item for item in contents)
        parent = name.removesuffix("/resource.json")
        assert metadata["scope"] == ("DG" if parent == QUERY else "G")
        assert metadata["version"] == (2 if parent == QUERY else 1)
        assert metadata["attributes"]["lastModification"]["actor"] == "external"
        listed.add(name)
        listed.update(f"{parent}/{item}" for item in contents)
    assert listed == files and manifest_count == 17
    print(f"ZIP y árbol: {len(files)} archivos idénticos, {len(data)} JSON válidos y {manifest_count} manifiestos.")
    return data


def verify_tags():
    tags = parse(TAG_EXPORT.read_bytes())["tags"]
    names = {tag["name"] for tag in tags}
    assert len(names) == len(tags) == 103
    with CSV.open(encoding="utf-8-sig", newline="") as stream:
        source_rows = {r["Tag Name"]: r for r in csv.DictReader(stream)}
    with (OUT / "tag-mapping.csv").open(encoding="utf-8-sig", newline="") as stream:
        mapping = list(csv.DictReader(stream))
    assert len(mapping) == 103 and {r["Tag original"] for r in mapping} == names == source_rows.keys()
    assert Counter(row["Acceso original"] for row in mapping) == {"RO": 69, "R/W": 34}

    evidence = {}
    with ZipFile(VISION) as source:
        for path in source.namelist():
            if path.endswith("/window.bin"):
                name = path.split("/")[-2]
                raw = gzip.decompress(source.read(path))
                evidence[name] = {m.decode() for m in re.findall(
                    rb"\[(?:default|Sicma21_TagsProvider)\]([A-Za-z0-9_]+)", raw)}
    referenced = set.union(*evidence.values())
    assert len(referenced) == 68 and evidence.keys() == WINDOWS.keys()
    assert referenced <= names
    for row in mapping:
        name = row["Tag original"]
        source = source_rows[name]
        assert row["Dirección CJ1M"] == source["Address"]
        assert row["Acceso original"] == source["Client Access"]
        assert row["Tipo KepServerEX"] == source["Data Type"]
        assert row["Ruta de simulación"] == SIM + name
        assert row["Tipo Ignition"] == ("Int4" if source["Data Type"] == "Word" else "Boolean")
        assert {w for w in row["Ventanas Vision"].split(" | ") if w} == {
            win for win, refs in evidence.items() if name in refs}
        assert bool(row["Vista Perspective"]) == (name in referenced)
    for tag in tags:
        name = tag["name"]
        assert tag["tagType"] == "AtomicTag" and tag["valueSource"] == "memory"
        assert tag["dataType"] == ("Int4" if name in COUNTERS else "Boolean")
        assert type(tag["value"]) is (int if name in COUNTERS else bool) and not tag["value"]
        safe_keys = {"name", "tagType", "valueSource", "dataType", "value"}
        if name in COUNTERS:
            safe_keys |= {"historyEnabled", "historyProvider", "historicalDeadband", "historicalDeadbandStyle"}
            assert tag["historyEnabled"] and tag["historyProvider"] == HISTORIAN
        if name in ALARMS:
            safe_keys.add("alarms")
            assert len(tag["alarms"]) == 1
            alarm = tag["alarms"][0]
            assert alarm["mode"] == "WhenTrue" and alarm["name"] == "SIM_" + name
            assert alarm["displayPath"].startswith("AURA_SIM/") and not alarm["shelvingAllowed"]
            assert "activePipeline" not in alarm and "clearPipeline" not in alarm
        assert safe_keys == tag.keys()
    print("Contrato: 103/103 señales, 100 Boolean, 3 Int4, 68/68 referencias Vision, 3 históricos y 2 alarmas.")
    return referenced


def walk(root):
    yield root
    children = root.get("children", [])
    assert len({child["meta"]["name"] for child in children}) == len(children)
    for child in children:
        yield from walk(child)


def verify_transform(code, numeric):
    tree = ast.parse("def render(value, quality):\n" + code)
    nodes = list(ast.walk(tree))
    assert not any(isinstance(n, (ast.Import, ast.ImportFrom, ast.Assign)) for n in nodes)
    for call in (n for n in nodes if isinstance(n, ast.Call)):
        assert ast.unparse(call.func) in {"quality.isGood", "unicode"}
    scope = {"__builtins__": {}, "unicode": str}
    exec(compile(tree, "generated_transform", "exec"), scope)

    class Quality:
        def __init__(self, good):
            self.good = good

        def isGood(self):
            return self.good

    render = scope["render"]
    assert render(None, Quality(True)).endswith("Sin comunicación")
    assert render(1, Quality(False)).endswith("Sin comunicación")
    if numeric:
        assert render(65535, Quality(True)).endswith("65535 piezas")
        assert render(0, Quality(True)).endswith("0 piezas")
    else:
        assert render(True, Quality(True)) != render(False, Quality(True))


def verify_views(data, referenced, sample):
    prefix = f"{PERSPECTIVE}/views/"
    views = {name.removeprefix(prefix).removesuffix("/view.json"): obj for name, obj in data.items()
             if name.startswith(prefix) and name.endswith("/view.json")}
    assert len(views) == 11
    pages = data[f"{PERSPECTIVE}/page-config/config.json"]["pages"]
    assert len(pages) == 5 and pages.keys() == PAGES.keys()
    for url, page in pages.items():
        assert page["viewPath"] == PAGES[url][1] and page["viewPath"] in views
        for dock in page["docks"]["top"]:
            assert dock["viewPath"] in views
    session = data[f"{PERSPECTIVE}/session-props/props.json"]["props"]
    assert session["locale"] == "es-ES" and session["timeZoneId"] == "Europe/Madrid"

    native_types = set()
    for path in (sample / PERSPECTIVE / "views").rglob("view.json"):
        native_types.update(node["type"] for node in walk(parse(path.read_bytes())["root"]))
    assert native_types, f"Muestra Perspective inaccesible: {sample}"

    seen, destinations, popups = set(), set(), {}
    transform_count = 0
    tag_pattern = re.compile(r"\[AURA_SIM\]([A-Za-z0-9_]+)")
    for view, body in views.items():
        assert {"custom", "props", "params", "propConfig", "root"} == body.keys()
        assert body["root"]["type"] == "ia.container.flex"
        for node in walk(body["root"]):
            props = node.get("props", {})
            kind = node["type"]
            assert kind in native_types
            if kind == "ia.display.view":
                assert props["path"] in views
            classes = props.get("style", {}).get("classes")
            if classes:
                assert f"{PERSPECTIVE}/style-classes/{classes}/style.json" in data
            if kind == "ia.container.coord":
                assert props["mode"] == "percent"
                for child in node["children"]:
                    pos = child["position"]
                    assert 0 <= pos["x"] < pos["x"] + pos["width"] <= 1
                    assert 0 <= pos["y"] < pos["y"] + pos["height"] <= 1
            for event in node.get("events", {}).values():
                assert set(event) == {"onActionPerformed"}
                action = event["onActionPerformed"]
                assert kind == "ia.input.button" and action["scope"] == "C"
                config = action["config"]
                if action["type"] == "nav":
                    assert config["page"] in pages and config["newTab"] is False
                    destinations.add(config["page"])
                else:
                    assert action["type"] == "popup" and config["type"] == "open"
                    key = config["id"]
                    assert config["viewPath"] in views
                    assert config["viewPath"] == EQUIPMENT[key][1]
                    assert key not in popups and config["showCloseIcon"]
                    popups[key] = config["viewPath"]
                    if key in VALVES:
                        assert config["viewParams"] == {"valveId": key}
                        assert views[config["viewPath"]]["propConfig"]["params.valveId"] == {"paramDirection": "input"}
            for prop, entry in node.get("propConfig", {}).items():
                assert entry.keys() == {"binding"}
                binding = entry["binding"]
                cfg = binding["config"]
                assert not cfg.get("bidirectional") and not binding.get("bidirectional")
                if binding["type"] == "query":
                    assert view == "Pages/UserHistory" and cfg["queryPath"] == "getAuditEvents"
                    assert cfg["returnFormat"] == "dataset"
                    assert cfg["parameters"].keys() == {"usuario", "fechaInicio", "fechaFin"}
                    filters = next(c for c in body["root"]["children"] if c["meta"]["name"] == "Filter")
                    by_name = {f["meta"]["name"] for f in filters["children"]}
                    assert by_name >= {"Actor", "From", "Through"}
                    for value in cfg["parameters"].values():
                        ref = re.findall(r"\{\.\./Filter/([A-Za-z]+)\.props\.value\}", value)
                        assert len(set(ref)) == 1 and ref[0] in by_name
                    continue
                assert binding["type"] == "tag" and prop == "props.text"
                matches = tag_pattern.findall(cfg["tagPath"])
                assert matches and set(matches) <= referenced
                seen.update(matches)
                if cfg["mode"] == "expression":
                    assert view == "Equipment/Valve"
                    valve_routes = dict(re.findall(r'"(CV_\d)", "\[AURA_SIM\]([^"]+)"', cfg["tagPath"]))
                    index = {"Manual": 0, "XH": 1, "XL": 2}[node["meta"]["name"]]
                    assert valve_routes == {key: tags[index] for key, tags in VALVES.items()}
                    assert cfg["tagPath"].startswith("case({view.params.valveId}, ")
                    assert cfg["tagPath"].endswith(', "")')
                else:
                    assert cfg["mode"] == "direct" and cfg["tagPath"] == SIM + matches[0]
                    assert len(matches) == 1
                assert len(binding["transforms"]) == 1 and binding["transforms"][0]["type"] == "script"
                verify_transform(binding["transforms"][0]["code"], matches[0] in COUNTERS)
                transform_count += 1

    assert seen == referenced and destinations == pages.keys() and popups.keys() == EQUIPMENT.keys()
    journal = next(n["props"] for n in walk(views["Pages/AlarmHistory"]["root"])
                   if n["type"] == "ia.display.alarmjournaltable")
    assert journal["name"] == JOURNAL and journal["filter"]["conditions"]["source"] == "prov:AURA_SIM:/tag:*"
    pens = next(n["props"]["pens"] for n in walk(views["Pages/TagHistory"]["root"])
                if n["type"] == "ia.chart.powerchart")
    assert {pen["data"]["source"] for pen in pens} == {SIM + name for name in COUNTERS}
    assert {pen["display"]["styles"]["normal"]["stroke"]["color"] for pen in pens} == {
        color for _, color in COUNTERS.values()}
    print(f"Perspective: {len(views)} vistas, {len(pages)} páginas, {len(popups)} popups, "
          f"{transform_count} transformaciones probadas y 68 tags vinculados.")


def verify_sqlite(data):
    info = data[f"{QUERY}/resource.json"]["attributes"]
    assert info["enabled"] and info["database"] == DATABASE and info["useMaxReturnSize"]
    sql = (TREE / QUERY / "query.sql").read_text(encoding="utf-8")
    assert sql == (TOOLS / "getAuditEvents.sim.sql").read_text(encoding="utf-8")
    assert sql.startswith("SELECT") and info["type"] == "Query"
    params = {p["identifier"]: p["sqlType"] for p in info["parameters"]}
    assert params == {"usuario": 12, "fechaInicio": -5, "fechaFin": -5}
    with sqlite3.connect(":memory:") as connection:
        connection.executescript((TOOLS / "audit-fixture.sql").read_text(encoding="utf-8"))
        tests = [
            (None, None, None, 4), ("", None, None, 4), ("sim_operador", None, None, 3),
            ("sim_mantenimiento", None, None, 1),
            (None, 1798106520000, 1798106640000, 2),
            (None, 1798106640000, 1798106640000, 1),
            ("sim_operador", 1798106520000, 1798106640000, 1),
            (None, 1798106820000, 1798106520000, 0), ("ausente", None, None, 0),
        ]
        for actor, start, end, rows in tests:
            args = {"usuario": actor, "fechaInicio": start, "fechaFin": end}
            result = connection.execute(sql, args).fetchall()
            assert len(result) == rows
            assert all(row[2] == "Simulación" and row[1].startswith("sim_") for row in result)
            dates = [row[0] for row in result]
            assert dates == sorted(dates, reverse=True)
        connection.executemany("INSERT INTO audit_events VALUES (?, ?, ?, ?, ?, ?)",
                               ((i, 1798106820000 + i, "sim_operador", "Simulación", "Prueba", "1")
                                for i in range(10, 610)))
        assert len(connection.execute(sql, {"usuario": "", "fechaInicio": None, "fechaFin": None}).fetchall()) == 500
    print(f"Auditoría SQLite: {len(tests) + 1} escenarios aprobados, incluidos límites de fecha y 500 filas.")


def verify_isolation(data):
    strings = "\n".join(json.dumps(obj, ensure_ascii=False) for obj in data.values())
    assert not re.search(r"\[(?:default|Sicma21_TagsProvider|Sample_Tags|System)\]", strings, re.I)
    assert not re.search(r"https?://|opc\.tcp:|jdbc:|password|credential|Sicma21_DB_Local|Alarmas_SICMA21|"
                         r"Historian_Sicma21|system\.tag|system\.db|writeBlocking|writeAsync", strings, re.I)
    assert set(re.findall(r"\[([A-Za-z0-9_]+)\]", strings)) == {"AURA_SIM"}
    assert all(not name.endswith((".bin", ".py", ".db", ".gwbk")) for name in data)
    assert BACKUP_HASH not in strings
    print("Aislamiento: sin endpoints, credenciales, manejadores de escritura ni proveedores operativos.")


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", type=Path, default=DEFAULT_SAMPLE)
    args = parser.parse_args()
    data = verify_package()
    referenced = verify_tags()
    verify_views(data, referenced, args.sample)
    verify_sqlite(data)
    verify_isolation(data)


if __name__ == "__main__":
    main()

