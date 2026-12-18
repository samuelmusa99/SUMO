from collections import defaultdict
from pathlib import Path
from statistics import mean
import csv
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent / 'parada_fernandez_padilla_2041'
SETUPS = {
    2026: (RUNS / 'corridas_2026/fernandez_padilla', RUNS / 'corridas_2026/fernandez_padilla/1/colas.xml'),
    2041: (RUNS / 'corridas/control', RUNS / 'corridas/colas/control/1/colas.xml'),
}
LANES = ('madre_vieja_salida_0', 'madre_vieja_salida_1', '592256719#1_0', '592256719#1_1',
         'madevieja_hacialecheria_0', 'madevieja_hacialecheria_1',
         'costanera_bissau_haciacaminoreal_0', 'costanera_bissau_haciacaminoreal_1',
         '-495730009#2_0')

def save(filename, rows):
    with (HERE / filename).open('w', newline='', encoding='utf-8-sig') as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def local_movement(edges):
    if edges[0] == 'lecheria_salida' and edges[-1] == 'bissau_entrada':
        return 'Lecheria a Bissau', '592256719#1', 'bissau_entrada'
    if edges[0] == '-495730009#2' and 'salida_bissau_1' in edges:
        direction = 'Lecheria' if '172344969#9' in edges else 'Barcelona'
        return f'Bissau a {direction}', None, 'salida_bissau_1'

def measure_routes(folder, year):
    observed = defaultdict(list)
    public = ET.parse(folder / 'rutas.xml')
    departure = {t.get('id'): float(t.get('depart')) - float(t.get('departDelay'))
                 for t in ET.parse(folder / 'viajes.xml').findall('tripinfo')}
    cohort = defaultdict(set)
    if year == 2041:
        for scheduled in ET.parse(folder / 'demanda.xml').findall('vehicle'):
            movement = local_movement(scheduled.find('route').get('edges').split())
            if movement and 900 <= float(scheduled.get('depart')) < 4500:
                cohort[movement[0]].add(scheduled.get('id'))
    crossed = defaultdict(set)
    for v in public.findall('vehicle'):
        route = v.find('route')
        if route is None or route.get('exitTimes') is None or v.get('id') not in departure:
            continue
        edges = route.get('edges').split()
        movement = local_movement(edges)
        if movement is None:
            continue
        name, start, end = movement
        times = list(map(float, route.get('exitTimes').split()))
        stop = times[edges.index(end)]
        begin = times[edges.index(start)] if start else departure[v.get('id')]
        if stop >= 0 and v.get('id') in cohort[name]:
            crossed[name].add(v.get('id'))
        if stop >= 0 and 900 <= begin < 4500 and stop >= begin:
            observed[name].append(stop - begin)
    return observed, cohort, crossed, departure.keys()

def paos_queues(path, lengths, year):
    values = defaultdict(list)
    for _, step in ET.iterparse(path):
        if step.tag != 'data':
            continue
        if 900 <= float(step.get('timestep')) < 4500:
            sample = {l.get('id'):float(l.get('queueing_length')) for l in step.iter('lane')}
            for lane in LANES:
                if lane in lengths:
                    values[lane].append(sample.get(lane, 0))
        step.clear()
    return [{'anio': year, 'semilla': 1, 'carril': lane, 'longitud_modelada_m': lengths[lane],
             'muestras': len(samples), 'cola_media_m': round(mean(samples), 2),
             'cola_maxima_m': max(samples), 'porcentaje_maximo_longitud':round(100*max(samples)/lengths[lane], 1)}
            for lane,samples in values.items()]

def main():
    net = ET.parse(HERE.parents[3] / '01_Red_Y_Demanda/propuesta_final/costanera_fernandez_padilla_2026.net.xml')
    lengths = {l.get('id'): float(l.get('length')) for l in net.findall('./edge/lane')}
    routes = []
    queues = []
    for year, (root, queue) in SETUPS.items():
        for seed in range(1, 6):
            observed, cohort, crossed, inserted = measure_routes(root / str(seed), year)
            for movement in sorted(observed.keys() | cohort.keys()):
                times = observed[movement]
                routes.append({'anio': year, 'semilla': seed, 'movimiento': movement,
                               'observados': len(times), 'tiempo_medio_s': round(mean(times), 2) if times else None,
                               'tiempo_maximo_s': max(times) if times else None,
                               'programados_hora_2041': len(cohort[movement]) if year == 2041 else None,
                               'insertados_hasta_5400_2041': len(cohort[movement] & inserted) if year == 2041 else None,
                               'cruzaron_hasta_5400_2041': len(crossed[movement]) if year == 2041 else None})
        queues.extend(paos_queues(queue, lengths, year))
    save('bissau_movimientos.csv', routes)
    save('colas_locales_semilla_1.csv', queues)

if __name__ == '__main__':
    main()
