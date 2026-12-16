import csv
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent

def read_run(folder, seed, case):
    stats = ET.parse(folder / 'estadisticas.xml').getroot()
    trips = ET.parse(folder / 'viajes.xml').getroot()
    intervals = ET.parse(folder / 'tramos.xml').getroot()
    edges = {edge.get('id'): edge.attrib for edge in intervals.findall('interval/edge')}
    def measure(edge, metric, default=0.0):
        return float(edges.get(edge, {}).get(metric, default))
    vehicles = stats.find('vehicles')
    return {
        'semilla': seed,
        'escenario': case,
        'viajes_completados': sum(float(trip.get('arrival')) >= 0 for trip in trips.findall('tripinfo')),
        'pendientes': int(vehicles.get('waiting')),
        'en_red': int(vehicles.get('running')),
        'perdida_media_s': float(stats.find('vehicleTripStatistics').get('timeLoss')),
        'acceso_costanera_s': measure('semaforo_caminoreal_costanera', 'traveltime'),
        'acceso_costanera_veh_h': measure('semaforo_caminoreal_costanera', 'entered'),
        'acceso_ejercito_s': measure('semaforo_caminoreal_elejercito', 'traveltime'),
        'acceso_ffaa_s': measure('semaforo_caminoreal_FA', 'traveltime'),
        'acceso_colinas_s': measure('av_proyeccion_salida', 'traveltime'),
        'hacia_colinas_veh_h': measure('av_proyeccion_entrada', 'entered'),
        'desde_colinas_veh_h': measure('av_proyeccion_salida', 'entered'),
        'hacia_perrokero_veh_h': measure('semaforocaminorea_haciaperrokero', 'entered'),
        'espera_antes_perrokero_veh_s': measure('FA_3_antes', 'waitingTime'),
        'colisiones': int(stats.find('safety').get('collisions')),
        'teletransportes': int(stats.find('teleports').get('total')),
    }

def main():
    runs = []
    for i in range(1, 6):
        name = f'semilla_{i}'
        for case, folder in (
            ('sin_avenida', ROOT.parent / 'sin_avenida' / name),
            ('84_anterior', ROOT.parent / 'con_avenida' / name),
            ('84_nuevo', ROOT / name),
        ):
            runs.append(read_run(folder, i, case))
    with (ROOT / 'comparacion_2041.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(runs[0]), delimiter=';')
        writer.writeheader()
        writer.writerows(runs)
    for key in list(runs[0])[2:]:
        print(key, *(round(mean(r[key] for r in runs if r['escenario'] == c), 2)
                     for c in ('sin_avenida', '84_anterior', '84_nuevo')))
    for i in range(1, 6):
        print(i, [(r['viajes_completados'], r['acceso_costanera_s']) for r in runs if r['semilla'] == i])

if __name__ == '__main__':
    main()
