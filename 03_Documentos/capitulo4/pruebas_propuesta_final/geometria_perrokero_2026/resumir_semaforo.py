from statistics import mean
from xml.etree import ElementTree as ET
from probar import RUNS
from resumir import stats, write, structure
from probar_semaforo import PLANS, SIGNAL

CASES = ('actual','rampas_alargadas',*PLANS)
EDGES = ('FA_3','FA_3_antes','avrio_1','FA_1','res_salida')

def validate():
    baseline = RUNS/'rampas_alargadas.net.xml'
    for case in PLANS:
        net = RUNS/f'{case}.net.xml'
        original = ET.parse(baseline).getroot()
        revised = ET.parse(net).getroot()
        for tag in ('edge','junction','connection','tlLogic'):
            a,b = ([ET.tostring(x) for x in root.findall(tag) if x.get('id')!=SIGNAL or tag!='tlLogic']
                   for root in (original,revised))
            assert a==b,tag

def queue(case):
    root = RUNS/'colas'/case/'1'
    values = {edge: [] for edge in EDGES}
    for _,step in ET.iterparse(root/'colas.xml'):
        if step.tag!='data':
            continue
        if 900 <= float(step.get('timestep')) < 4500:
            lanes={lane.get('id'):float(lane.get('queueing_length')) for lane in step.iter('lane')}
            for edge in EDGES:
                values[edge].append(max(lanes.get(f'{edge}_{i}',0) for i in (0,1)))
        step.clear()
    assert all(len(v)==720 for v in values.values())
    return [{'escenario':case,'tramo':edge,'cola_media_m':round(mean(v),2),'cola_maxima_m':max(v)}
            for edge,v in values.items()]

if __name__=='__main__':
    validate()
    rows=[stats(case,seed,RUNS/'colas' if seed==1 and case in PLANS else RUNS)
          for seed in range(1,6) for case in CASES]
    for seed in range(1,6):
        assert len({r['programados'] for r in rows if r['semilla']==seed})==1
    write('semaforo_resultados_por_semilla.csv',rows)
    summary = [{'indicador':key,**{case:round(mean(r[key] for r in rows if r['escenario']==case),2)
                                  for case in CASES}} for key in list(rows[0])[2:]]
    write('semaforo_comparacion.csv',summary)
    write('semaforo_colas_semilla_1.csv',[row for case in CASES for row in queue(case)])
    for row in summary:
        print(*row.values())
