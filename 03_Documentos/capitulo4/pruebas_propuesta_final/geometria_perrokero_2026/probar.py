from concurrent.futures import ThreadPoolExecutor
from math import dist
from pathlib import Path
import csv
import subprocess
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3] / '01_Red_Y_Demanda/propuesta_final/costanera_fernandez_padilla_2026.net.xml'
INPUT = HERE.parent / 'parada_fernandez_padilla_2041/corridas_2026/fernandez_padilla'
RUNS = HERE / 'corridas'
DECK = tuple(f'perozo_tablero_{side}_{end}' for side in ('norte','sur') for end in (1,2))
SCENARIOS = {
    'actual': (0, 0, 0),
    'rampas_alargadas': (16, -16, 0),
    'tablero_hacia_sur': (12, -20, -4),
}
LANE_EDGES = ('puente_subida_hacia_norte', 'puente_bajada_hacia_norte',
              'puente_subida_hacia_sur', 'puente_bajada_hacia_sur',
              'puente_hacia_norte', 'puente_hacia_sur', 'FA_3_antes', 'FA_2_despues',
              'FA_3', 'FA_1', 'FA_2', 'avrio_1', 'avrio_2', 'res_salida',
              'fuerzas_armadas_entrada_nivel', 'fuerzas_armadas_entrada',
              'fuerzas_armadas_salida', 'bifurcacion_FA_perrokero')

def points(element):
    return [tuple(map(float, point.split(','))) for point in element.get('shape','').split()]

def chain(path):
    result = [0.]
    for a,b in zip(path,path[1:]):
        result.append(result[-1] + dist(a[:2],b[:2]))
    return result

def write_shape(element, vertices):
    element.set('shape',' '.join(','.join(f'{value:.5f}' for value in v) for v in vertices))

def shift_shape(element, start, end, unit, ramp=None):
    vertices = points(element)
    if not vertices:
        return
    distances = chain(vertices)
    total = distances[-1]
    shifted = []
    for vertex, offset in zip(vertices, distances):
        portion = offset / total if total else 0
        delta = start + (end-start)*portion
        shifted.append((vertex[0]+delta*unit[0], vertex[1]+delta*unit[1], *vertex[2:]))
    new = chain(shifted)
    if ramp is not None:
        assert new[-1] > 0
        shifted = [(v[0], v[1], 6*(s/new[-1] if ramp else 1-s/new[-1]))
                   for v,s in zip(shifted,new)]
    if 'length' in element.attrib and total and start != end:
        element.set('length',f'{float(element.get("length"))+new[-1]-total:.5f}')
    write_shape(element,shifted)

def prepare():
    RUNS.mkdir(exist_ok=True)
    geometry = []
    networks = {}
    for case,(north,south,deck) in SCENARIOS.items():
        moves = dict.fromkeys(DECK,deck)
        moves.update(perozo_bajada_norte=north, perozo_rampa_norte=north, perozo_bajada_sur=south)
        tree = ET.parse(BASE)
        root = tree.getroot()
        a,b = [root.find(f"./junction[@id='{i}']") for i in DECK[:2]]
        vector = tuple(float(b.get(k))-float(a.get(k)) for k in ('x','y'))
        length = dist(vector,(0,0))
        unit = tuple(i/length for i in vector)
        if case != 'actual':
            for j in root.findall('junction'):
                delta = moves.get(j.get('id'),0)
                if delta:
                    for attr,axis in zip(('x','y'),unit):
                        j.set(attr,f'{float(j.get(attr))+delta*axis:.5f}')
                    shift_shape(j,delta,delta,unit)
            for e in root.findall('edge'):
                edge = e.get('id')
                if edge.startswith(':'):
                    delta = moves.get(edge[1:].rsplit('_',1)[0],0)
                    if delta:
                        for lane in e.findall('lane'):
                            shift_shape(lane,delta,delta,unit)
                    continue
                start,end = (moves.get(e.get(field),0) for field in ('from','to'))
                ramp = True if edge.startswith('puente_subida') else False if edge.startswith('puente_bajada') else None
                if start or end or ramp is not None:
                    for element in (e,*e.findall('lane')):
                        shift_shape(element,start,end,unit,ramp)
            path = RUNS / f'{case}.net.xml'
            tree.write(path,encoding='utf-8',xml_declaration=True)
        else:
            path = BASE
        networks[case] = path
        for edge in LANE_EDGES[:6]:
            e = root.find(f"./edge[@id='{edge}']")
            lane = e.find('lane')
            vertices = points(lane)
            legs = [(dist(a[:2],b[:2]), (b[2] if len(b)>2 else 0) - (a[2] if len(a)>2 else 0))
                    for a,b in zip(vertices,vertices[1:])]
            geometry.append({'escenario':case,'tramo':edge,'longitud_horizontal_m':round(sum(l for l,z in legs),2),
                             'pendiente_maxima_pct':round(max(abs(z/l)*100 for l,z in legs if l),2),
                             'cota_inicio_m':vertices[0][2] if len(vertices[0])>2 else 0,
                             'cota_fin_m':vertices[-1][2] if len(vertices[-1])>2 else 0})
    with (HERE/'geometria.csv').open('w',newline='',encoding='utf-8-sig') as file:
        writer=csv.DictWriter(file,fieldnames=geometry[0].keys())
        writer.writeheader()
        writer.writerows(geometry)
    return networks

def run(case,net,seed,queues=False):
    folder = RUNS / ('colas' if queues else '') / case / str(seed)
    folder.mkdir(parents=True,exist_ok=True)
    source = INPUT / str(seed)
    additional = ET.Element('additional')
    ET.SubElement(additional,'edgeData',id='perrokero',begin='900',end='4500',period='3600',
                  file='tramos.xml',edges=' '.join(LANE_EDGES))
    ET.ElementTree(additional).write(folder/'detector.xml')
    queue_args = ['--queue-output','colas.xml','--queue-output.period','5'] if queues else []
    with (folder/'sumo.log').open('w') as log:
        subprocess.run(['sumo','-n',str(net),'-r',f'{source/"transporte.xml"},{source/"demanda.xml"}',
                        '-a',f'{source/"paradas.xml"},detector.xml','--end','5400','--seed',str(seed),
                        '--time-to-teleport','-1','--no-step-log','true','--statistic-output','estadisticas.xml',
                        '--tripinfo-output','viajes.xml','--tripinfo-output.write-unfinished','true',*queue_args],
                        cwd=folder,stdout=log,stderr=subprocess.STDOUT,check=True)
    print(case,seed,flush=True)

if __name__ == '__main__':
    networks = prepare()
    with ThreadPoolExecutor(max_workers=5) as pool:
        tasks = [pool.submit(run,case,net,seed) for seed in range(1,6) for case,net in networks.items()]
        for task in tasks:
            task.result()
