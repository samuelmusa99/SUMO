from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
SOURCE = Path(r'C:/Users/samue_yffy/Desktop/TRABAJO DE GRADO/SUMO-final-aforo-2026/01_Red_Y_Demanda/propuesta_final')
BASE = SOURCE / 'costanera.net.xml'
VARIANT = HERE / 'red_variante.net.xml'
DEMAND = HERE.parent / 'colinas_30/2041/demanda_ajustada/sin_avenida'
BAY = 'bahia_fernandez_padilla'
BUS_IDS = ('lech_cost_P', 'lech_cost_C')
APPROACHES = ('592256719#6', '592256719#7', 'curva_caminoreal', 'semaforo_caminoreal_costanera', 'ejercito4')

def prepare():
    scratch = HERE / 'corridas'
    scratch.mkdir(exist_ok=True)
    rebuilt = scratch / 'reconstruida.net.xml'
    with (scratch / 'netconvert.log').open('w') as log:
        subprocess.run(['netconvert', '-s', str(BASE), '-e', str(HERE/'bahia.edg.xml'),
                        '-x', str(HERE/'bahia.con.xml'), '-o', str(rebuilt),
                        '--offset.disable-normalization', 'true', '--geometry.avoid-overlap', 'false',
                        '--no-turnarounds', 'true', '--junctions.corner-detail', '5',
                        '--junctions.limit-turn-speed', '5.5', '--internal-junctions.vehicle-width', '3',
                        '--rectangular-lane-cut', 'false'], stdout=log, stderr=subprocess.STDOUT, check=True)
    # Transfer the two rebuilt junctions and their connections into the calibrated network.
    old, new = [ET.parse(path).getroot() for path in (BASE, rebuilt)]
    junctions = {'1835269364', 'cruce_camino_real'}
    incoming = {x.get('id') for x in new.findall('edge') if x.get('to') in junctions}
    internal = lambda key: any(key.startswith(':' + node + '_') for node in junctions)
    for tag, match in (
        ('edge', lambda x: x.get('id') == BAY or internal(x.get('id'))),
        ('junction', lambda x: x.get('id') in junctions or internal(x.get('id'))),
        ('connection', lambda x: x.get('from') in incoming or internal(x.get('from'))),
    ):
        original = [x for x in old.findall(tag) if match(x)]
        index = list(old).index(original[0])
        for x in original:
            old.remove(x)
        for x in new.findall(tag):
            if match(x):
                old.insert(index, x)
                index += 1
    old_lane = old.find(f"edge[@id='{BAY}']/lane")
    assert float(old_lane.get('length')) >= 50, old_lane.attrib
    assert old.find(f"connection[@from='{BAY}'][@to='curva_caminoreal']") is not None
    ET.ElementTree(old).write(VARIANT, encoding='utf-8', xml_declaration=True)

def run(case, seed, queue=False, year=2041):
    runs = HERE / ('corridas_2026' if year == 2026 else 'corridas')
    folder = (runs / 'colas' if queue and year == 2041 else runs) / case / str(seed)
    folder.mkdir(parents=True, exist_ok=True)
    variant = case == 'fernandez_padilla'
    network = VARIANT if variant else BASE
    demand_file = SOURCE / 'demanda_perozo_2026.rou.xml' if year == 2026 else DEMAND / f'semilla_{seed}/demanda.rou.xml'
    demand = ET.parse(demand_file)
    for route in demand.getroot().iter('route'):
        route.set('edges', route.get('edges').removesuffix(' colinas_actual'))
    demand.write(folder/'demanda.xml', encoding='utf-8')
    transport = ET.parse(SOURCE/'costanera.rou.xml')
    stops = ET.parse(SOURCE/'paradas.add.xml')
    if variant:
        stops.getroot().find("busStop[@id='bs_1']").attrib.update(
            lane=BAY+'_0', startPos='15', endPos='35', name='Fernández Padilla')
        for flow in transport.getroot().findall('flow'):
            if flow.get('id') in BUS_IDS:
                flow.set('via', BAY)
    transport.write(folder/'transporte.xml', encoding='utf-8')
    stops.write(folder/'paradas.xml', encoding='utf-8')
    detector = ET.Element('additional')
    ET.SubElement(detector,'edgeData', id='accesos', begin='900', end='4500', period='3600',
                  file='accesos.xml', edges=' '.join(APPROACHES + ((BAY,) if variant else ())))
    ET.ElementTree(detector).write(folder/'detector.xml', encoding='utf-8')
    import shutil
    sumo = shutil.which('sumo')
    queue_args = ['--queue-output', 'colas.xml', '--queue-output.period', '5'] if queue else []
    with (folder/'sumo.log').open('w') as log:
        subprocess.run([sumo, '-n', str(network), '-r', 'transporte.xml,demanda.xml',
                        '-a', 'paradas.xml,detector.xml', '--end','5400', '--seed',str(seed),
                        '--time-to-teleport','-1','--tripinfo-output','viajes.xml',
                        '--tripinfo-output.write-unfinished','true','--statistic-output','estadisticas.xml',
                        '--stop-output','detenciones.xml','--vehroute-output','rutas.xml',
                        '--vehroute-output.exit-times','true','--no-step-log','true', *queue_args],
                       cwd=folder, stdout=log, stderr=subprocess.STDOUT, check=True)
    print(case, seed, flush=True)

if __name__ == '__main__':
    import sys
    queue = '--colas' in sys.argv[1:]
    if not queue:
        prepare()
    seeds = [int(s) for s in sys.argv[1:] if s != '--colas'] or ([1] if queue else list(range(1,6)))
    with ThreadPoolExecutor(max_workers=5) as pool:
        tasks = [pool.submit(run, case, i, queue) for case in ('control','fernandez_padilla') for i in seeds]
        for task in tasks:
            task.result()



