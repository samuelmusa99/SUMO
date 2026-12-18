import csv
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / 'corridas'
CASES = ('control', 'fernandez_padilla')
APPROACHES = {
    'costanera': 'semaforo_caminoreal_costanera',
    'lech_previo': '592256719#6',
    'lech_junto_bahia': '592256719#7',
    'curva': 'curva_caminoreal',
    'ejercito': 'ejercito4',
    'bahia': 'bahia_fernandez_padilla',
}

def report(case, seed, runs):
    folder = runs / case / str(seed)
    def xml(name):
        return ET.parse(folder / (name + '.xml'))
    stats = xml('estadisticas')
    trips = xml('viajes').findall('tripinfo')
    stops = xml('detenciones').findall('stopinfo')
    values = {
        'escenario': case,
        'semilla': seed,
        'llegadas': sum(float(t.get('arrival')) >= 0 for t in trips),
        'demora_red_s': float(stats.find('vehicleTripStatistics').get('timeLoss')),
    }
    for key in ('loaded', 'inserted', 'running', 'waiting'):
        values[key] = int(stats.find('vehicles').get(key))
    for key in ('departDelay', 'departDelayWaiting'):
        values[key] = float(stats.find('vehicleTripStatistics').get(key))
    for name, edge in APPROACHES.items():
        sample = xml('accesos').find(f".//edge[@id='{edge}']")
        for key in ('traveltime', 'waitingTime', 'entered', 'left'):
            values[f'{name}_{key}'] = float(sample.get(key, 'nan')) if sample is not None else None
    for stop in ('bs_0', 'bs_1'):
        events = [e for e in stops if e.get('busStop') == stop]
        values[stop + '_atenciones'] = len(events)
        values[stop + '_parada_media_s'] = mean(float(e.get('ended')) - float(e.get('started')) for e in events) if events else None
    public = {t.get('id'): float(t.get('duration')) + float(t.get('departDelay'))
              for t in trips if t.get('id').startswith(('lech_cost_P.', 'lech_cost_C.')) and float(t.get('arrival')) >= 0}
    return values, public

def write(name, rows):
    with (ROOT / name).open('w', encoding='utf-8-sig', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def local_public_times(folder):
    vehicles = ET.parse(folder / 'rutas.xml').findall('vehicle')
    times = {}
    for vehicle in vehicles:
        if not vehicle.get('id').startswith(('lech_cost_P.', 'lech_cost_C.')):
            continue
        route = vehicle.find('route')
        if route is None or vehicle.get('arrival') is None:
            continue
        edges = route.get('edges').split()
        exits = list(map(float, route.get('exitTimes').split()))
        times[vehicle.get('id')] = exits[edges.index('ejercito4')] - exits[edges.index('592256719#6')]
    return times

def comparison(runs, seeds):
    rows = []
    for seed in seeds:
        const = Path(CASES[0]) / str(seed) / 'demanda.xml'
        variant = Path(CASES[1]) / str(seed) / 'demanda.xml'
        assert (runs / const).read_bytes() == (runs / variant).read_bytes()
        control, public_control = report(CASES[0], seed, runs)
        test, public_test = report(CASES[1], seed, runs)
        matched = public_control.keys() & public_test.keys()
        for result, public in ((control, public_control), (test, public_test)):
            result['transporte_viajes_emparejados'] = len(matched)
            result['transporte_tiempo_medio_s'] = mean(public[i] for i in sorted(matched))
            if runs.name == 'corridas_2026':
                times = local_public_times(runs / result['escenario'] / str(seed))
                result['transporte_tramo_local_s'] = mean(times[i] for i in sorted(matched))
            rows.append(result)
    return rows

def summarize(runs, year):
    rows = comparison(runs, range(1, 6))
    write(f'comparacion_{year}_por_semilla.csv', rows)
    results = []
    for key in list(rows[0])[2:]:
        groups = [[row[key] for row in rows if row['escenario'] == case and row[key] is not None] for case in CASES]
        control, test = [mean(group) if group else None for group in groups]
        results.append({'indicador': key, 'camino_real': control, 'fernandez_padilla': test,
                        'diferencia': test - control if test is not None and control is not None else None})
    write(f'comparacion_{year}.csv', results)
    print(*(tuple(row.values()) for row in results), sep='\n')

def queue_comparison(runs=RUNS / 'colas', year=2041):
    result = []
    for case in CASES:
        times = ET.parse(runs / case / '1' / 'colas.xml').findall('data')
        times = [t for t in times if 900 <= float(t.get('timestep')) < 4500]
        for name, edge in APPROACHES.items():
            if name == 'bahia' and case == 'control':
                continue
            lengths = []
            for step in times:
                lengths.append(max((float(l.get('queueing_length')) for l in step.iter('lane')
                                    if l.get('id').startswith(edge + '_')), default=0))
            result.append({'escenario': case, 'tramo': name, 'muestras': len(lengths),
                           'cola_media_m': mean(lengths), 'cola_maxima_m': max(lengths)})
    write(f'colas_{year}_semilla_1.csv', result)
    print(*(tuple(row.values()) for row in result), sep='\n')

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--year', type=int, choices=(2026, 2041), default=2041)
    args = parser.parse_args()
    if args.year == 2026:
        runs = ROOT / 'corridas_2026'
        summarize(runs, args.year)
        queue_comparison(runs, args.year)
    else:
        summarize(RUNS, args.year)

