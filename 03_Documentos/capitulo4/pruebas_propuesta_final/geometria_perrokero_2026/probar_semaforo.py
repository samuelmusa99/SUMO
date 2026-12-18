from concurrent.futures import ThreadPoolExecutor
from xml.etree import ElementTree as ET

from probar import RUNS, prepare, run

SIGNAL = 'interseccion_avrio_FA'
PLANS = {
    'verde_37_ciclo_120': (37, 26),
    'verde_37_ciclo_124': (37, 30),
}

def load_plans():
    original = RUNS / 'rampas_alargadas.net.xml'
    if not original.exists():
        prepare()
    networks = {}
    for case,(north,river) in PLANS.items():
        tree = ET.parse(original)
        program = tree.find(f"./tlLogic[@id='{SIGNAL}']")
        phases = program.findall('phase')
        assert [(phase.get('duration'),phase.get('state')) for phase in phases] == [
            ('33','GGGrrrrrrrrrr'),('3','yyyrrrrrrrrrr'),
            ('20','rrrGGGGrrrrrr'),('3','rrryyyyrrrrrr'),
            ('25','rrrrrrrGGrrrr'),('3','rrrrrrryyrrrr'),
            ('30','rrrrrrrrrGGGG'),('3','rrrrrrrrryyyy')]
        phases[0].set('duration',str(north))
        phases[6].set('duration',str(river))
        net = RUNS / f'{case}.net.xml'
        tree.write(net,encoding='utf-8',xml_declaration=True)
        networks[case] = net
    return networks

if __name__=='__main__':
    networks = load_plans()
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs = [pool.submit(run,case,net,seed,seed==1)
                for seed in range(1,6) for case,net in networks.items()]
        for job in jobs:
            job.result()
