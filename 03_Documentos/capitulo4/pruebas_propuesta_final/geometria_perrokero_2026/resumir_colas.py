from statistics import mean
from xml.etree import ElementTree as ET
from probar import RUNS, SCENARIOS
from resumir import write

edges = ('avrio_1','FA_1','FA_3','res_salida','FA_2_despues','fuerzas_armadas_entrada',
         'puente_subida_hacia_norte','puente_subida_hacia_sur')
rows = []
for case in SCENARIOS:
    lengths = {edge: [] for edge in edges}
    for _, step in ET.iterparse(RUNS/'colas'/case/'1/colas.xml'):
        if step.tag != 'data':
            continue
        if 900 <= float(step.get('timestep')) < 4500:
            queues = {lane.get('id'): float(lane.get('queueing_length')) for lane in step.iter('lane')}
            for edge in edges:
                lengths[edge].append(max((queues.get(f'{edge}_{i}',0) for i in (0,1)),default=0))
        step.clear()
    for edge,samples in lengths.items():
        assert len(samples)==720
        rows.append({'escenario':case,'tramo':edge,'muestras':len(samples),
                     'cola_media_m':round(mean(samples),2),'cola_maxima_m':max(samples)})
write('colas_semilla_1.csv', rows)
for row in rows:
    print(*row.values())
