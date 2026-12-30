"""Build a P&ID-aligned process overview from the immutable v0.2.1 ZIP."""
import copy
import hashlib
import json
from zipfile import ZipFile, ZIP_DEFLATED

import redesign_v02 as r

BASE = r.g.OUT / 'AURA_PERSPECTIVE_DEV_v0.2.1.zip'
TREE = r.g.OUT / 'AURA_PERSPECTIVE_DEV_V022'
ZIP = r.g.OUT / 'AURA_PERSPECTIVE_DEV_v0.2.2.zip'
MAIN = r.view_path('Pages/Main')
W, H = 1000, 660
INK, MUTED, EDGE, AIR = '#24374b', '#526579', '#9cabb8', '#73a6b0'
STEEL, TRACK, PALE = '#cbd5df', '#e5ebf0', '#f8fafc'
nodes = []


def place(n, x, y, w, h):
    assert 0 <= x < x+w <= W and 0 <= y < y+h <= H, n['meta']['name']
    nodes.append(r.g.on_map(n, x/W, y/H, w/W, h/H))
    return n


def box(name, x, y, w, h, fill, border=None, radius=0, **extra):
    style = {'backgroundColor': fill, 'borderRadius': f'{radius}px', **extra}
    if border:
        style['border'] = '1px solid '+border
    return place(r.g.label(name, '', style=style), x,y,w,h)


def txt(name, value, x,y,w,h, size=12, bold=False, align='center', color=INK):
    return place(r.label(name, value, size, 650 if bold else 400, color,
                         textAlign=align, whiteSpace='nowrap', overflow='hidden'), x,y,w,h)


def line(name, x1,y1,x2,y2, color=AIR, thickness=2):
    assert x1==x2 or y1==y2
    if x1==x2:
        box(name,x1,min(y1,y2),thickness,abs(y2-y1),color)
    else:
        box(name,min(x1,x2),y1,abs(x2-x1),thickness,color)


def sensor(tag, caption, x,y,w=42,h=19):
    n=txt('Sensor_'+tag, caption, x,y,w,h, 10, True)
    n['props']['style'].update(backgroundColor='#e2e8f0', border='1px solid #cbd5e1', borderRadius='5px')
    n['propConfig']={'props.style.backgroundColor':{'binding':{
        'type':'tag','config':{'mode':'direct','tagPath':'[AURA_SIM]'+tag,'fallbackDelay':2.5},
        'transforms':[{'type':'script','code':'\tif not quality.isGood() or value is None:\n\t\treturn "#fef3c7"\n\treturn "#a7f3d0" if value else "#e2e8f0"'}]}}}


def equipment(old, key, caption, x,y,w,h):
    n=copy.deepcopy(r.by_name(old['children'],key)); n['props']['text']=caption
    n['props']['style'].update(fontSize='12px',minHeight='0px',backgroundColor='#ffffff',
                               border='1px solid #94a3b8',borderRadius='6px')
    place(n,x,y,w,h)


def camera(name, caption, x,y):
    box(name+'Body',x+11,y,25,12,'#64748b',radius=3)
    box(name+'Lens',x+32,y+2,8,8,'#256c92',radius=3)
    txt(name,caption,x,y+13,51,17,10,True)


def cylinder(i, x,y, vertical=False, rotary=False):
    # Schematic silhouettes only: no inferred live extension or movement.
    if vertical:
        box(f'CY{i}Body',x,y,34,52,STEEL,EDGE,5)
        box(f'CY{i}Cap',x+3,y+6,28,5,'#8fa2b2',radius=2)
        box(f'CY{i}Rod',x+13,y+52,8,24,'#64748b',radius=2)
        txt(f'CY{i}Label',f'CY-{i:02}',x-10,y-21,54,18,11,True)
        sensor(f'B2_XH_{i:02}',f'XH{i}',x+40,y+1,36)
        sensor(f'B2_XL_{i:02}',f'XL{i}',x+40,y+30,36)
    elif rotary:
        box(f'CY{i}Body',x,y,42,42,STEEL,EDGE,18)
        box(f'CY{i}Rod',x+13,y+13,16,16,'#64748b',radius=8)
        txt(f'CY{i}Label',f'CY-{i:02}',x-8,y-20,58,18,11,True)
        sensor(f'B1_XH_{i:02}',f'XH{i}',x-46,y-4,38)
        sensor(f'B1_XL_{i:02}',f'XL{i}',x-46,y+24,38)
    else:
        box(f'CY{i}Body',x,y,76,28,STEEL,EDGE,5)
        box(f'CY{i}Cap',x+5,y+4,5,20,'#8fa2b2',radius=2)
        box(f'CY{i}Rod',x+76,y+10,45,8,'#64748b',radius=2)
        txt(f'CY{i}Label',f'CY-{i:02}',x,y-23,76,20,11,True)
        sensor(f'B1_XH_{i:02}',f'XH{i}',x,y+32,36)
        sensor(f'B1_XL_{i:02}',f'XL{i}',x+41,y+32,36)


def build(old):
    nodes.clear()
    # One shared pneumatic header, with branches to each valve. The lines
    # identify relationships, not individual pneumatic ports or tube routing.
    txt('AirTitle','ALIMENTACIÓN NEUMÁTICA',30,12,240,23,11,True,'left',MUTED)
    line('AirHeader',24,42,950,42)
    line('AirRailB1',24,42,24,551)
    for i,y in [(4,205),(3,350),(2,435),(1,535)]:
        line(f'AirB1_{i}',24,y+15,42,y+15)
        line(f'ValveToCY_{i}',125,y+15, {2:365,4:270}.get(i,175),y+15)
    for i,x in [(5,590),(6,738),(7,886)]:
        line(f'AirB2_{i}',x+39,42,x+39,65)
        line(f'ValveToCY_{i}',x+39,96,x+39,143)
    # Two distinct orthogonal conveyor decks, with M-001 bottom and M-002 right.
    box('Belt1',402,232,86,390,TRACK,EDGE,22)
    box('B1Deck',414,250,62,343,STEEL,EDGE,8)
    for j in range(13): box(f'B1Roller{j}',419,260+j*25,52,3,'#9dacba',radius=1)
    box('B1Return',420,242,50,50,'#b4c0cb',EDGE,24)
    box('Belt2',510,232,458,82,TRACK,EDGE,22)
    box('B2Deck',536,244,400,58,STEEL,EDGE,8)
    for j in range(15): box(f'B2Roller{j}',548+j*26,250,3,46,'#9dacba',radius=1)
    box('B2Return',520,248,50,50,'#b4c0cb',EDGE,24)
    txt('Belt1Title','BANDA 1',398,630,94,23,13,True)
    txt('Belt2Title','BANDA 2',825,317,135,23,13,True)
    # B1 four stations in their physical order, left of the vertical conveyor.
    for i,y in [(4,205),(3,350),(2,435),(1,535)]:
        equipment(old,f'CV_{i}',f'CV-{i:02}',42,y,83,30)
        cylinder(i,{2:365,4:270}.get(i,175),y if i!=2 else y-6,rotary=i==2)
    # Hoppers TK-002 above TK-001, between cylinders and the B1 belt.
    for i,y,ls in [(2,350,(4,3)),(1,535,(2,1))]:
        box(f'TK{i}',303,y-3,64,35,'#dbe6ef',EDGE,8)
        txt(f'TK{i}Label',f'TK-00{i}',305,y,61,29,11,True)
        sensor(f'B1_LS_{ls[0]:02}',f'LS{ls[0]}',319,y-25,37)
        sensor(f'B1_LS_{ls[1]:02}',f'LS{ls[1]}',319,y+37,37)
    camera('CI2','CI-02',347,282)
    camera('CI1','CI-01',347,474)
    box('CS1Body',361,596,24,12,'#64748b',radius=3)
    for j,c in enumerate(('#60a5fa','#e87979','#6ee7b7')):
        box('CS1Channel'+str(j),364+j*6,599,5,6,c,radius=2)
    txt('CS1','CS-01',346,609,50,19,10,True)
    sensor('B1_ZS_06','ZS6',352,258,42)
    for i,y in [(5,345),(4,375),(3,426),(2,518),(1,552)]:
        sensor(f'B1_ZS_{i:02}',f'ZS{i}',493,y,42)
    # B2 stations above the horizontal deck, left-to-right 5, 6, 7.
    for i,x in [(5,590),(6,738),(7,886)]:
        equipment(old,f'CV_{i}',f'CV-{i:02}',x,65,78,31)
        cylinder(i,x+22,139,vertical=True)
    for i,x in [(7,560),(8,636),(9,747)]:
        sensor(f'B2_ZS_{i:02}',f'ZS{i}',x,319,42)
    sensor('B2_ZS_10','ZS10',864,207,50)
    camera('CI3','CI-03',810,194)
    # The P&ID names CI-03 here; the tag inventory uses B2_CI_04. Static
    # identification avoids implying the two are verified equivalent.
    equipment(old,'MOTOR_1','M-001',408,578,74,34)
    equipment(old,'MOTOR_2','M-002',887,250,74,34)
    # Robot work zone: under B2 and to the right of B1, like the source P&ID.
    box('RobotZone',558,366,410,269,'#f1f5f9','#bac8d4',12)
    txt('RobotZoneTitle','ZONA ROBOT',578,378,170,24,12,True,'left',MUTED)
    box('RobotPlinth',678,572,157,24,'#a1afbd',EDGE,5)
    box('RobotBase',700,552,114,24,'#73889a',radius=7)
    box('RobotPedestal',727,497,62,63,'#e3b448', '#be9032',9)
    box('RobotUpperArm',742,446,42,90,'#e3b448','#be9032',12,transform='rotate(26deg)')
    box('RobotForearm',771,421,112,30,'#e3b448','#be9032',12,transform='rotate(-18deg)')
    box('RobotShoulder',743,474,37,37,'#d49c30','#b48024',18)
    box('RobotElbow',763,432,32,32,'#d49c30','#b48024',16)
    box('RobotWrist',866,407,27,34,'#64748b',radius=6)
    box('RobotTool',877,436,8,22,'#475569',radius=2)
    equipment(old,'RBT_FANUC','Robot FANUC',686,600,141,27)
    txt('Legend','Gris: inactivo  ·  verde: activo  ·  ámbar: calidad no válida',566,641,425,17,10,False,'left',MUTED)
    return r.g.component('ia.container.coord','Cell',{'mode':'percent','style':{
        'backgroundColor':PALE,'border':'1px solid #d5dee8','borderRadius':'8px',
        'minHeight':'660px','minWidth':'850px'}},basis='660px',children=list(nodes))


def main():
    before=hashlib.sha256(BASE.read_bytes()).hexdigest()
    with ZipFile(BASE) as z: r.FILES={n:z.read(n) for n in z.namelist()}
    v=r.load(MAIN)
    process=r.by_name(v['root']['children'],'Process')
    process['children'][0]['props']['text']='Vista del proceso · disposición P&ID'
    content=process['children'][1]
    old=r.by_name(content['children'],'Cell')
    content['children'][0]=build(old)
    content['props']['style']['overflowX']='auto'
    r.by_name(content['children'],'MapHelp')['props']['text']='Selecciona CV, M-001, M-002 o Robot FANUC para consultar señales. Disposición esquemática basada en P&ID; no representa medidas ni movimientos reales.'
    r.save(MAIN,v)
    project=r.load('project.json'); project.update(title='AURA_PERSPECTIVE_DEV_V022',description='AURA v0.2.2 - Vista de proceso según P&ID'); r.save('project.json',project)
    assert len({n['meta']['name'] for n in nodes})==len(nodes)
    assert {n['meta']['name'] for n in nodes if 'events' in n}==set(r.g.EQUIPMENT)
    r.verify()
    with ZipFile(BASE) as prev:
        assert {k for k in r.FILES if r.FILES[k]!=prev.read(k)}=={MAIN,'project.json'}
    for name,data in r.FILES.items():
        dest=TREE/name; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(data)
    with ZipFile(ZIP,'w',ZIP_DEFLATED) as z:
        for name,data in sorted(r.FILES.items(),key=lambda i:(i[0]!='project.json',i[0])): z.writestr(name,data)
    with ZipFile(ZIP) as z:
        assert z.testzip() is None and all(z.read(n)==(TREE/n).read_bytes() for n in z.namelist())
    assert hashlib.sha256(BASE.read_bytes()).hexdigest()==before
    print(f'PASS: {len(nodes)} native schematic components, exact previous project preserved, 10 popup actions, only Main and project metadata changed.')


if __name__=='__main__': main()
