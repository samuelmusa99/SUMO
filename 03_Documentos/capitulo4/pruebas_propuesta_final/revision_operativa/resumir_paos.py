from statistics import mean
from auditar import ET, HERE, save, paos_queues

runs = HERE / 'corridas_paos'
edges = {
    'madre_vieja': 'madre_vieja_salida',
    'receptor_barcelona': '592256719#1',
    'receptor_lecheria': 'madevieja_hacialecheria',
    'costanera_hacia_lecheria': 'costanera_haciamadrevieja',
    'lecheria_hacia_camino_real': 'lecheria_haciacaminoreal',
    'salida_bissau': '-495730009#2',
}
rows = []
for seed in range(1, 6):
    for cycle in (66, 70):
        folder = runs / str(cycle) / str(seed)
        stats = ET.parse(folder / 'estadisticas.xml')
        vehicles = stats.find('vehicles')
        row = {'ciclo_s': cycle, 'semilla': seed,
               'programados': int(vehicles.get('loaded')),
               'llegadas': int(vehicles.get('inserted')) - int(vehicles.get('running')),
               'pendientes_insercion': int(vehicles.get('waiting')),
               'perdida_red_s': float(stats.find('vehicleTripStatistics').get('timeLoss'))}
        for label, edge in edges.items():
            local = ET.parse(folder / 'tramos.xml').find(f".//edge[@id='{edge}']")
            for attribute in ('traveltime', 'left', 'waitingTime'):
                row[f'{label}_{attribute}'] = float(local.get(attribute, 'nan'))
        rows.append(row)
    assert rows[-1]['programados'] == rows[-2]['programados']
save('paos_2041_por_semilla.csv', rows)
results = []
for field in list(rows[0])[2:]:
    a,b = [mean(row[field] for row in rows if row['ciclo_s']==cycle) for cycle in (66,70)]
    results.append({'indicador':field,'ciclo_66':round(a,2),'ciclo_70':round(b,2),'diferencia':round(b-a,2)})
save('paos_2041_comparacion.csv', results)
net = ET.parse(HERE.parents[3]/'01_Red_Y_Demanda/propuesta_final/costanera.net.xml')
lengths = {l.get('id'):float(l.get('length')) for l in net.findall('./edge/lane')}
queue = []
for cycle in (66, 70):
    for row in paos_queues(runs / str(cycle) / '1/colas.xml', lengths, 2041):
        queue.append(dict(ciclo_s=cycle, **row))
save('paos_2041_colas_semilla_1.csv', queue)
for row in results:
    print(*row.values())
