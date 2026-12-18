from probar import BASE, RUNS, points, ET, HERE
import csv

def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]

def delta(a,b):
    return (a[0]-b[0],a[1]-b[1])

def intersect(a,b,c,d):
    r,s = delta(b,a),delta(d,c)
    det = cross(r,s)
    if abs(det) < 1e-8:
        return
    t,u = cross(delta(c,a),s)/det,cross(delta(c,a),r)/det
    if 0<=t<=1 and 0<=u<=1:
        return t,u

def altitude(a,b,t):
    z = [(v[2] if len(v)>2 else 0) for v in (a,b)]
    return z[0]+(z[1]-z[0])*t

def check(paths, output):
    rows = []
    for case,path in paths.items():
        r=ET.parse(path)
        for side in ('norte','sur'):
            for name in ('subida_hacia','hacia','bajada_hacia'):
                edge=f'puente_{name}_{side}'
                upper = points(r.find(f"./edge[@id='{edge}']/lane"))
                for lane_id in (':interseccion_avrio_FA_7_0', ':interseccion_avrio_FA_7_1'):
                    lower = points(r.find(f".//lane[@id='{lane_id}']"))
                    for a,b in zip(upper,upper[1:]):
                        for c,d in zip(lower,lower[1:]):
                            result=intersect(a,b,c,d)
                            if result is not None:
                                t,u=result
                                rows.append({'escenario':case,'tramo_elevado':edge,'carril_inferior':lane_id,
                                             'diferencia_entre_ejes_m':round(altitude(a,b,t)-altitude(c,d,u),3)})
    with output.open('w',newline='',encoding='utf-8-sig') as out:
        writer=csv.DictWriter(out,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(*row.values())

if __name__=='__main__':
    check({'actual': BASE, 'rampas_alargadas': RUNS/'rampas_alargadas.net.xml',
           'tablero_hacia_sur': RUNS/'tablero_hacia_sur.net.xml'}, HERE/'cruce_ejes.csv')
