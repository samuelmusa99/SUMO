from math import hypot
from auditar import HERE, ET, save

network = ET.parse(HERE.parents[3] / '01_Red_Y_Demanda/propuesta_final/costanera_fernandez_padilla_2026.net.xml')
rows = []
for edge in network.findall('edge'):
    name = edge.get('id')
    if not name.startswith(('puente_subida', 'puente_bajada')):
        continue
    rising = name.startswith('puente_subida')
    lane = edge.find('lane')
    points = [tuple(map(float, p.split(',')[:2])) for p in lane.get('shape').split()]
    deck = points[-1] if rising else points[0]
    toe = points[-2] if rising else points[1]
    junction = network.find(f"./junction[@id='{edge.get('from' if rising else 'to')}']")
    dx,dy = (toe[0]-deck[0],toe[1]-deck[1])
    span = hypot(dx,dy)
    junction_distance = ((float(junction.get('x'))-deck[0])*dx + (float(junction.get('y'))-deck[1])*dy)/span
    rows.append({'tramo': name, 'pendiente_actual_pct': round(600/span,2), 'distancia_inclinada_m':round(span,2),
                 'nodo_extremo':junction.get('id'), 'distancia_proyectada_tablero_nodo_m':round(junction_distance,2),
                 'exceso_sobre_nodo_al_10pct_m':round(60-junction_distance,2),
                 'exceso_sobre_nodo_al_8pct_m': round(75-junction_distance,2)})
save('rampas_perrokero.csv', rows)
