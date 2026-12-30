"""Correct the v0.2 defects observed in the 8089 Perspective session."""
import copy
import hashlib
from zipfile import ZipFile, ZIP_DEFLATED

import redesign_v02 as r

NAME = 'AURA_PERSPECTIVE_DEV_V021'
TREE = r.g.OUT / NAME
ZIP = r.g.OUT / 'AURA_PERSPECTIVE_DEV_v0.2.1.zip'


def fix_layout(node, parent_direction=None):
    # Perspective defaults flex children to shrinkable; that collapses nested
    # card content when the page is taller than the viewport. Make the page
    # scroll rather than each card, and use width rather than height as the
    # flex basis for signal labels in horizontal groups.
    props = node.get('props', {})
    if parent_direction is not None:
        pos = node.setdefault('position', {})
        if parent_direction == 'column':
            pos.setdefault('basis', 'auto')
            pos['shrink'] = 0
        elif props.get('style', {}).get('classes') == 'signal':
            pos.update(basis='235px', grow=1, shrink=1)
            props['style'].update(minWidth='190px', minHeight='42px')
    if node['type'] == 'ia.container.flex':
        direction = props.get('direction', 'column')
        if parent_direction is not None:
            props.setdefault('style', {})['overflow'] = 'visible'
        for child in node.get('children', []):
            fix_layout(child, direction)
    elif node['type'] == 'ia.container.coord':
        # Coordinate children have explicit geometry; do not touch it.
        props.setdefault('style', {})['minHeight'] = '365px'


def repair():
    r.make()
    for path in list(r.FILES):
        if not path.endswith('/view.json'):
            continue
        view = r.load(path)
        fix_layout(view['root'])
        # Explicit minHeight prevents collapsed KPI cards across flex wraps.
        for n in r.walk(view['root']):
            if n['meta']['name'] == 'Counters':
                n['props']['style']['minHeight'] = '100px'
            elif n['meta']['name'].startswith('Card_STAT_'):
                n['props']['style']['minHeight'] = '100px'
                n['position']['shrink'] = 1
            elif n['meta']['name'] == 'Journal':
                # The 8.3 component's gateway filter is a top-level property.
                n['props'].pop('filter', None)
                n['props']['conditions'] = {'source': 'prov:AURA_SIM:/tag:*', 'displayPath': '', 'provider': 'AURA_SIM'}
            elif n['meta']['name'] == 'Audit':
                params=n['propConfig']['props.data']['binding']['config']['parameters']
                # Named Query String type is native enum 7. SQLite casts the
                # millisecond strings to INTEGER, preserving 64-bit precision.
                for param in ('fechaInicio','fechaFin'):
                    params[param]=params[param].replace('toMillis(', 'toStr(toMillis(').removesuffix('))')+')))' 
        r.save(path,view)
    qpath=r.g.QUERY+'/resource.json'
    query=r.load(qpath)
    for p in query['attributes']['parameters']:
        p['sqlType']=7
    r.save(qpath,query)
    project=r.load('project.json'); project.update(title=NAME,description='AURA v0.2.1 · Correcciones del banco 8089'); r.save('project.json',project)
    r.verify()


if __name__ == '__main__':
    originals = [r.BASE, r.ZIP]
    hashes = [hashlib.sha256(x.read_bytes()).hexdigest() for x in originals]
    repair()
    for name,data in r.FILES.items():
        dest=TREE/name; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
    with ZipFile(ZIP,'w',ZIP_DEFLATED) as z:
        for name,data in sorted(r.FILES.items(),key=lambda i:(i[0]!='project.json',i[0])):
            z.writestr(name,data)
    with ZipFile(ZIP) as z:
        assert z.testzip() is None and all(z.read(n)==(TREE/n).read_bytes() for n in z.namelist())
    assert hashes==[hashlib.sha256(x.read_bytes()).hexdigest() for x in originals]
    print('PASS: v0.1 and v0.2 unchanged; v0.2.1 archive matches editable tree.')
