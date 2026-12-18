from csv import DictWriter
from statistics import mean
from xml.etree import ElementTree as ET
from probar import HERE, RUNS, SCENARIOS, BASE

SEGMENTS = {
    'paso_elevado_norte': ('puente_hacia_norte',),
    'paso_elevado_sur': ('puente_hacia_sur',),
    'rampas_norte': ('puente_subida_hacia_norte','puente_bajada_hacia_norte'),
    'rampas_sur': ('puente_subida_hacia_sur','puente_bajada_hacia_sur'),
    'avenida_rio': ('avrio_1',),
    'ffaa_nivel_norte_a_sur': ('FA_3',),
    'ffaa_nivel_norte_a_sur_limites_fijos': ('FA_3_antes','FA_3'),
    'ffaa_nivel_sur_a_norte': ('FA_1',),
    'ffaa_nivel_salida_norte_limites_fijos': ('FA_2','FA_2_despues'),
    'residencias': ('res_salida',),
    'salida_puente_norte': ('FA_2_despues',),
    'salida_puente_sur': ('fuerzas_armadas_entrada',),
}

def structure(net):
    root = ET.parse(net)
    return ([ET.tostring(x).strip() for x in root.findall('tlLogic')],
            [x.attrib for x in root.findall('connection')],
            [(e.get('id'), tuple((lane.get('id'), lane.get('allow'),lane.get('speed'))
              for lane in e.findall('lane'))) for e in root.findall('edge')])

def write(name,rows):
    with (HERE/name).open('w', newline='',encoding='utf-8-sig') as out:
        writer = DictWriter(out,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def stats(scenario,seed,root=RUNS):
    folder = root / scenario / str(seed)
    tree = ET.parse(folder/'estadisticas.xml')
    v = tree.find('vehicles')
    t = tree.find('vehicleTripStatistics')
    row = {'escenario':scenario,'semilla':seed,'programados':int(v.get('loaded')),
           'llegadas':int(v.get('inserted'))-int(v.get('running')),
           'en_red':int(v.get('running')),'pendientes_insercion':int(v.get('waiting')),
           'perdida_media_red_s':float(t.get('timeLoss')),
           'demora_media_insercion_s':float(t.get('departDelay')),
           'colisiones':int(tree.find('safety').get('collisions'))}
    segments = {e.get('id'):e.attrib for e in ET.parse(folder/'tramos.xml').findall('.//edge')}
    for segment,edges in SEGMENTS.items():
        attributes = [segments[edge] for edge in edges]
        row[f'{segment}_tiempo_s'] = sum(float(e.get('traveltime','nan')) for e in attributes)
        row[f'{segment}_espera_veh_s'] = sum(float(e.get('waitingTime',0)) for e in attributes)
        if len(edges)==1:
            row[f'{segment}_salidas'] = int(attributes[0].get('left',0))
    return row

if __name__=='__main__':
    for case in SCENARIOS:
        if case != 'actual':
            assert structure(BASE) == structure(RUNS/f'{case}.net.xml'),case
    rows = [stats(case,seed) for seed in range(1,6) for case in SCENARIOS]
    for seed in range(1,6):
        assert len({r['programados'] for r in rows if r['semilla']==seed})==1
    write('resultados_por_semilla.csv',rows)
    results = []
    for key in list(rows[0])[2:]:
        result={'indicador':key}
        for case in SCENARIOS:
            result[case] = round(mean(r[key] for r in rows if r['escenario']==case),3)
        results.append(result)
    write('comparacion.csv',results)
    for row in results:
        print(*row.values())
