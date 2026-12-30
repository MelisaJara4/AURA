"""Build a separate, read-only Perspective v0.2 from the immutable v0.1 ZIP."""
import ast
import copy
import hashlib
import json
import re
from zipfile import ZipFile, ZIP_DEFLATED

import generate as g

BASE = g.OUT / 'AURA_PERSPECTIVE_DEV_v0.1.zip'
NAME = 'AURA_PERSPECTIVE_DEV_V02'
TREE = g.OUT / NAME
ZIP = g.OUT / 'AURA_PERSPECTIVE_DEV_v0.2.zip'
P = g.PERSPECTIVE
BG, NAVY, INK, MUTED, BORDER, BLUE = '#f1f5f9', '#142b40', '#24374b', '#526579', '#d5dee8', '#2563eb'
CARD = {'backgroundColor': '#ffffff', 'border': '1px solid '+BORDER, 'borderRadius': '10px', 'padding': '16px', 'gap': '10px'}
FILES = {}


def load(path):
    return json.loads(FILES[path])


def save(path, value):
    FILES[path] = g.json_bytes(value)


def view_path(name):
    return f'{P}/views/{name}/view.json'


def view(name):
    return load(view_path(name))


def save_view(name, value):
    save(view_path(name), value)


def by_name(nodes, name):
    return next(n for n in nodes if n['meta']['name'] == name)


def label(name, text, size=14, weight=400, color=INK, **style):
    return g.label(name, text, style={'fontSize': f'{size}px', 'fontWeight': weight, 'color': color, **style})


def section(name, title, children, *, row=False):
    return g.flex(name, [label(name+'Heading', title, 17, 650), g.flex(name+'Contents', children, row=row)], style=CARD)


def root(nodes, **style):
    return g.flex('root', nodes, style={'backgroundColor': BG, 'padding': '20px', 'gap': '16px', 'overflow': 'auto', **style})


def walk(node):
    yield node
    for child in node.get('children', []):
        yield from walk(child)


def dynamic_signal(node):
    """Retain the original quality-aware text transform; add quality-aware color."""
    node = copy.deepcopy(node)
    text = node.get('propConfig', {}).get('props.text', {}).get('binding')
    if not text or text.get('type') != 'tag':
        return node
    name = node['meta']['name']
    source = node['props']['text']
    if name not in g.COUNTERS:
        warning = name in ('SCD_EST_ALM', 'SCD_EST_REQ_RESET')
        fault = name == 'SCD_EST_FAULT'
        command = 'Solicitud' in source or 'Solicitado' in str(text) or 'Mando manual' in source
        active = '#b91c1c' if fault else '#a16207' if warning else '#334155' if command else '#166534'
        color = copy.deepcopy(text)
        color['transforms'] = [{'type': 'script', 'code': '\tif not quality.isGood() or value is None:\n\t\treturn "#64748b"\n\treturn "'+active+'" if value else "#526579"'}]
        node['propConfig']['props.style.color'] = {'binding': color}
    node['props']['style'].update({'fontSize': '14px', 'classes': 'signal'})
    node['position'] = {'basis': '38px', 'shrink': 0}
    return node


def counter_cards(nodes):
    result = []
    for n in nodes:
        n = copy.deepcopy(n)
        tag = n['meta']['name']
        caption, color = g.COUNTERS[tag]
        n['props']['text'] = 'Sin comunicación'
        t = n['propConfig']['props.text']['binding']['transforms'][0]
        t['code'] = '\tif not quality.isGood() or value is None:\n\t\treturn u"Sin comunicación"\n\treturn unicode(value) + u" piezas"'
        n['props']['style'] = {'fontSize': '26px', 'fontWeight': 700, 'color': NAVY, 'whiteSpace': 'normal'}
        n['position'] = {'basis': 'auto', 'shrink': 0}
        card = g.flex('Card_'+tag, [label('Caption', 'Piezas '+caption.lower(), 14, 600, color), n], style={**CARD, 'borderTop': '3px solid '+color, 'minWidth': '170px'})
        card['position'] = {'basis': '220px', 'grow': 1, 'shrink': 1}
        result.append(card)
    return g.flex('Counters', result, row=True, style={'gap': '12px'})


def shape(name, x, y, w, h, color, **style):
    return g.on_map(label(name, '', backgroundColor=color, **style), x,y,w,h)


def schematic(old):
    nodes = old['children']
    # Native coordinate components; not a measured engineering drawing.
    deck = [shape('Belt1', .17,.24,.14,.67,'#cbd5e1', border='2px solid #94a3b8', borderRadius='5px'),
            shape('Belt2', .31,.24,.61,.18,'#cbd5e1', border='2px solid #94a3b8', borderRadius='5px')]
    for i in range(10):
        deck.append(shape('RollerV'+str(i), .183,.265+i*.06,.114,.009,'#9aa9b8'))
    for i in range(15):
        deck.append(shape('RollerH'+str(i), .323+i*.039,.26,.008,.14,'#9aa9b8'))
    deck += [g.on_map(label('Belt1Title','BANDA 1',13,650,MUTED,textAlign='center'),.14,.91,.20,.07),
             g.on_map(label('Belt2Title','BANDA 2',13,650,MUTED,textAlign='center'),.56,.43,.28,.07)]
    for i in range(1,8):
        original = copy.deepcopy(by_name(nodes,'CV_'+str(i)))
        original['props']['text'] = f'CV-{i:02}'
        original['props']['style'] = {'classes':'equipment','fontSize':'12px','minHeight':'28px'}
        x,y = (.015,.28+(i-1)*.15) if i<=4 else (.37+(i-5)*.18,.06)
        deck.append(g.on_map(original,x,y,.14,.10))
    # Robot silhouette from native editable shapes; no motion inferred from readiness.
    deck += [shape('RobotBase',.50,.79,.19,.07,'#64748b',borderRadius='4px'),
             shape('RobotColumn',.56,.60,.07,.19,'#94a3b8',borderRadius='8px'),
             shape('RobotArm',.57,.54,.17,.08,'#94a3b8',borderRadius='12px',transform='rotate(-25deg)'),
             shape('RobotWrist',.70,.47,.12,.07,'#64748b',borderRadius='8px',transform='rotate(23deg)')]
    for name,x,y,w,h,txt in [('RBT_FANUC',.44,.88,.32,.10,'Robot FANUC'),('MOTOR_1',.33,.75,.15,.11,'Servo B1'),('MOTOR_2',.80,.52,.18,.11,'Variador B2')]:
        n=copy.deepcopy(by_name(nodes,name)); n['props']['text']=txt
        deck.append(g.on_map(n,x,y,w,h))
    return g.component('ia.container.coord','Cell',{'mode':'percent','style':{'backgroundColor':'#f8fafc','border':'1px solid '+BORDER,'borderRadius':'8px'}},basis='365px',children=deck)


def make():
    with ZipFile(BASE) as z:
        FILES.update({n:z.read(n) for n in z.namelist()})
    oldmain = view('Pages/Main'); old = oldmain['root']['children']
    nav = view('Shared/Navigation')
    links = nav['root']['children'][0]['children']
    for n in links:
        page = n['events']['component']['onActionPerformed']['config']['page']
        n['props']['text'] = {'/':'Principal','/audit':'Usuarios','/alarms':'Alarmas','/trends':'Producción','/help':'Documentación'}[page]
    links.insert(3,g.button('NavDiagnostics','Diagnóstico',{'type':'nav','scope':'C','config':{'page':'/diagnostics','newTab':False}}))
    nav['root']['props']['style'].update({'backgroundColor':NAVY,'padding':'0','gap':'6px'})
    nav['root']['children'][0]['props']['style']['gap']='6px'
    save_view('Shared/Navigation',nav)
    head=view('Shared/Header')
    head['root']['children'][0]['children'][0]['props']['text']='AURA  ·  SICMA21'
    head['root']['children'][0]['children'][1]['props']['text']='BANCO DE SIMULACIÓN · SOLO LECTURA'
    head['root']['props']['style'].update({'backgroundColor':NAVY,'padding':'12px 20px','gap':'6px'})
    save_view('Shared/Header',head)
    counters=by_name(old,'Counters')['children']; states=by_name(old,'State')['children']; cell=by_name(old,'Cell')
    equipment_status=[dynamic_signal(by_name(cell['children'],tag)) for tag in ('B1_SER_01_ENA_MAN','B2_VFD_01_EN_MAN','RB_ROB_01_RDY')]
    for n in equipment_status: n['position']={'basis':'auto','shrink':0}
    state_nodes=[dynamic_signal(n) for n in states]
    alerts=[n for n in state_nodes if n['meta']['name'] in ('SCD_EST_ALM','SCD_EST_FAULT','SCD_EST_REQ_RESET')]
    normal=[n for n in state_nodes if n not in alerts]
    oldmain['root']=root([label('Title','Supervisión de la célula',28,700,NAVY),counter_cards(counters),
        section('AlertPanel','Alarmas y avisos',alerts,row=True),
        section('Process','Vista del proceso · esquema funcional',[schematic(cell),g.flex('EquipmentStatus',equipment_status,row=True),label('MapHelp','Selecciona un equipo para consultar sus señales. Posiciones esquemáticas.',12,400,MUTED)]),
        section('StatePanel','Estado de la célula',normal,row=True),
        section('Requests','Solicitudes de mando · solo lectura',[dynamic_signal(n) for n in by_name(old,'Commands')['children']],row=True)])
    save_view('Pages/Main',oldmain)
    # Diagnostic page exposes the entire existing tag contract, including reserve signals.
    tags=json.loads(g.TAG_EXPORT.read_text(encoding='utf-8'))['tags']
    lookup={t['name']:t for t in tags}
    groups=[]
    for prefix,title in [('B1_','Banda 1'),('B2_','Banda 2'),('RB_','Robot FANUC'),('SCD_','Control general'),('STAT_','Contadores'),('','Otras señales')]:
        names=[n for n in lookup if n.startswith(prefix)] if prefix else [n for n in lookup if not n.startswith(('B1_','B2_','RB_','SCD_','STAT_'))]
        if names:
            signals=[dynamic_signal(g.signal(n,n,'Pages/Diagnostics',number=n in g.COUNTERS,command=n in g.COMMAND or n.endswith('_MAN'))) for n in names]
            groups.append(section('Group'+str(len(groups)),title,signals,row=True))
    diag=copy.deepcopy(oldmain); diag['root']=root([label('Title','Diagnóstico de señales',28,700,NAVY),label('Info','103 tags de memoria · calidad del dato, no conexión física al equipo. Sin capacidad de escritura.',14,400,MUTED),*groups])
    save_view('Pages/Diagnostics',diag)
    manifest=f'{P}/views/Pages/Diagnostics/resource.json'; FILES[manifest]=FILES[f'{P}/views/Pages/Main/resource.json']
    for name,caption in [('Robot','Robot FANUC'),('Servo','Servomotor · Banda 1'),('VFD','Variador · Banda 2'),('Valve','Electroválvula')]:
        path='Equipment/'+name; v=view(path); kids=v['root']['children']; items=[]
        for n in kids[1:]:
            n=copy.deepcopy(n)
            if n['type']=='ia.container.flex': n['children']=[dynamic_signal(c) for c in n['children']]
            else: n=dynamic_signal(n)
            items.append(n)
        # Preserve parameterized valve bindings and all original job vectors.
        v['root']=root([label('EquipmentTitle',caption,23,700,NAVY),label('Mode','SIMULACIÓN · SOLO LECTURA',12,650,'#92400e',backgroundColor='#fef3c7',padding='8px',borderRadius='6px'),section('Signals','Señales del equipo',items),label('Locked','Mandos deshabilitados',14,650,MUTED,backgroundColor='#e2e8f0',padding='12px',borderRadius='6px',textAlign='center')],padding='16px')
        v['props']['defaultSize']={'width':560 if name=='Robot' else 440,'height':650 if name=='Robot' else 390}
        save_view(path,v)
    for name,title in [('TagHistory','Producción e histórico'),('AlarmHistory','Alarmas'),('UserHistory','Actividad de usuarios'),('Help','Documentación de la célula')]:
        path='Pages/'+name; v=view(path); kids=v['root']['children']; kids[0]=label('Title',title,28,700,NAVY)
        if name=='TagHistory': kids.insert(2,counter_cards(counters))
        if name=='AlarmHistory':
            kids[2]=section('CurrentPanel','Estado actual',[dynamic_signal(n) for n in kids[2]['children']],row=True)
            kids.insert(3,label('JournalTitle','Histórico de eventos',17,650))
        if name=='Help': kids=[kids[0],section('Documentation','Acerca de AURA',kids[1:])]
        v['root']=root(kids); save_view(path,v)
    config=load(f'{P}/page-config/config.json'); pages=config['pages']; pages['/diagnostics']=copy.deepcopy(pages['/']); pages['/diagnostics'].update(title='Diagnóstico',viewPath='Pages/Diagnostics'); pages['/trends']['title']='Producción'; pages['/help']['title']='Documentación'; save(f'{P}/page-config/config.json',config)
    for name,style in {'signal':{'padding':'8px 10px','backgroundColor':'#f8fafc','border':'1px solid '+BORDER,'borderRadius':'6px'},'equipment':{'backgroundColor':'#ffffff','color':NAVY,'border':'1px solid #94a3b8','borderRadius':'6px','fontWeight':650},'navigation':{'backgroundColor':'#233e56','color':'#ffffff','borderRadius':'6px','fontWeight':550}}.items():
        save(f'{P}/style-classes/{name}/style.json',{'base':{'style':style}})
    project=load('project.json'); project.update(title=NAME,description='AURA v0.2 · Supervisión de banco, solo lectura'); save('project.json',project)
    for path in list(FILES):
        if path.endswith('/resource.json'):
            m=load(path); m['attributes']['lastModification']['timestamp']='2026-12-28T00:00:00Z'; save(path,m)


def verify():
    with ZipFile(BASE) as z:
        original=set(re.findall(r'\[AURA_SIM\]([A-Za-z0-9_]+)', '\n'.join(z.read(n).decode() for n in z.namelist() if n.endswith('view.json'))))
    allviews='\n'.join(v.decode() for k,v in FILES.items() if k.endswith('view.json'))
    refs=set(re.findall(r'\[AURA_SIM\]([A-Za-z0-9_]+)',allviews))
    tags={t['name'] for t in json.loads(g.TAG_EXPORT.read_text(encoding='utf-8'))['tags']}
    assert original<=refs==tags and len(refs)==103
    assert 'writeBlocking' not in allviews and 'writeAsync' not in allviews and 'bidirectional' not in allviews
    cfg=load(f'{P}/page-config/config.json')['pages']; assert len(cfg)==6
    for p in cfg.values(): assert view_path(p['viewPath']) in FILES
    popups=[]; transforms=0
    class Quality:
        def __init__(self, good): self.good=good
        def isGood(self): return self.good
    for k in FILES:
        if not k.endswith('view.json'): continue
        for n in walk(load(k)['root']):
            children=n.get('children',[]); assert len({c['meta']['name'] for c in children})==len(children),k
            for binding in n.get('propConfig',{}).values():
                for transform in binding.get('binding',{}).get('transforms',[]):
                    if transform['type']!='script': continue
                    parsed=ast.parse('def render(value,quality):\n'+transform['code'])
                    assert not any(isinstance(x,(ast.Import,ast.ImportFrom)) for x in ast.walk(parsed))
                    sandbox={'__builtins__':{},'unicode':str}
                    exec(compile(parsed,'transform','exec'),sandbox)
                    for value in (True,False,0,65535,None):
                        for good in (True,False): assert isinstance(sandbox['render'](value,Quality(good)),str)
                    transforms+=1
            a=n.get('events',{}).get('component',{}).get('onActionPerformed')
            if a:
                assert a['type'] in ('nav','popup')
                if a['type']=='popup': popups.append(a['config']['id']); assert view_path(a['config']['viewPath']) in FILES
                else: assert a['config']['page'] in cfg
    assert set(popups)==set(g.EQUIPMENT) and len(popups)==10
    listed={'project.json'}; manifests=0
    for path in FILES:
        if path.endswith('.json'): load(path)
        if path.endswith('/resource.json'):
            listed.add(path); listed.update(path.rsplit('/',1)[0]+'/'+file for file in load(path)['files']); manifests+=1
    assert listed==set(FILES)
    with ZipFile(BASE) as old:
        assert FILES[g.QUERY+'/query.sql']==old.read(g.QUERY+'/query.sql')
    print(f'PASS: {len(FILES)} files, six pages, 10 equipment popup targets, 103/103 simulation tags, {len(original)} inherited references, no write events.')
    print(f'PASS: {manifests} manifests, {transforms} transforms × 10 cases; audit SQL unchanged.')


if __name__=='__main__':
    before=hashlib.sha256(BASE.read_bytes()).hexdigest()
    make(); verify()
    for path,data in FILES.items():
        dest=TREE/path; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
    with ZipFile(ZIP,'w',ZIP_DEFLATED) as z:
        for path,data in sorted(FILES.items(),key=lambda i:(i[0]!='project.json',i[0])): z.writestr(path,data)
    with ZipFile(ZIP) as z:
        assert z.testzip() is None and all(z.read(n)==(TREE/n).read_bytes() for n in z.namelist())
    assert hashlib.sha256(BASE.read_bytes()).hexdigest()==before
    print('PASS: archive matches editable tree; v0.1 ZIP unchanged:',before)
