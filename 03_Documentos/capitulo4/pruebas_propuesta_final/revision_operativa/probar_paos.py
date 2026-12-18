from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
from xml.etree import ElementTree as ET

FOLDER = Path(__file__).resolve().parent
CONTROL = FOLDER.parent / 'parada_fernandez_padilla_2041/corridas/control'
NET = FOLDER.parents[3] / '01_Red_Y_Demanda/propuesta_final/costanera.net.xml'
OUT = FOLDER / 'corridas_paos'
TLS = 'cluster_1832560256_1835269221_1835269336_7120285661'
EDGES = ('madre_vieja_salida', '592256719#1', 'madevieja_hacialecheria',
         'lecheria_haciacaminoreal', 'costanera_haciamadrevieja', '-495730009#2')

def run(seed, cycle):
    data = CONTROL / str(seed)
    folder = OUT / str(cycle) / str(seed)
    folder.mkdir(parents=True, exist_ok=True)
    additional = ET.Element('additional')
    network = NET
    if cycle == 70:
        tree = ET.parse(NET)
        program = tree.find(f"./tlLogic[@id='{TLS}']")
        phase = program.find('phase')
        assert phase.attrib == {'duration': '10', 'state': 'rrrrGGg'}
        phase.set('duration', '14')
        network = folder / 'paos.net.xml'
        tree.write(network, encoding='utf-8', xml_declaration=True)
    ET.SubElement(additional, 'edgeData', id='paos', begin='900', end='4500', period='3600',
                  edges=' '.join(EDGES), file='tramos.xml')
    ET.ElementTree(additional).write(folder / 'paos.add.xml')
    if seed == 1:
        queues = ['--queue-output', 'colas.xml', '--queue-output.period', '5']
    else:
        queues = []
    with (folder/'sumo.log').open('w') as log:
        subprocess.run(['sumo', '-n', str(network), '-r', f'{data/"transporte.xml"},{data/"demanda.xml"}',
                        '-a', f'{data/"paradas.xml"},paos.add.xml', '--end', '5400', '--seed', str(seed),
                        '--time-to-teleport', '-1', '--tripinfo-output', 'viajes.xml',
                        '--tripinfo-output.write-unfinished', 'true', '--statistic-output', 'estadisticas.xml',
                        '--no-step-log', 'true', *queues], cwd=folder, stdout=log, stderr=subprocess.STDOUT, check=True)
    print(cycle, seed, flush=True)

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=5) as pool:
        tasks = [pool.submit(run, seed, cycle) for seed in range(1, 6) for cycle in (66, 70)]
        for task in tasks:
            task.result()
