# Dos alternativas geométricas del distribuidor de Perrokero en SUMO

## Configuraciones

- **Actual.** Propuesta final de 2026 con las bahías de Puerto Guaica y Fernández Padilla. El perfil del distribuidor tiene cuatro tramos locales del 15 %.
- **Rampas alargadas.** Se conserva el tablero. Se desplazan 16 m hacia afuera los dos nodos norte y el nodo de reincorporación sur, siguiendo el eje del puente. La bifurcación de partida al sur queda fija y la pendiente se distribuye a lo largo de toda la rampa. Las rampas pasan a medir 60,28–62,50 m en proyección horizontal, con pendientes máximas de 9,60–9,95 %.
- **Tablero desplazado.** Se mueve el tablero 4 m hacia el sur. Los nodos norte se mueven 12 m hacia el norte y el empalme sur 20 m hacia el sur. La bifurcación de partida al sur queda fija. Las rampas pasan a medir 56,28–62,50 m, con pendientes máximas de 9,60–10,66 %. Un tanteo hacia el norte se excluyó de la comparación porque en dos de los cruces examinados la trayectoria inferior pasaba debajo de una rampa en lugar de debajo del tramo de tablero.

Se conservan los identificadores de tramos y carriles, la conectividad, las prioridades, la semaforización, las clases de vehículos admitidas y las velocidades límite. Las posiciones y longitudes de los tramos adyacentes se ajustan a los empalmes desplazados. La verificación geométrica comprueba los cruces entre los ejes de circulación de ambos tableros y los dos carriles del movimiento a nivel desde residencias hacia avenida Río. La diferencia de cotas fue de 6 m en los cuatro cruces comprobados para los tres escenarios. La diferencia entre ejes no equivale al gálibo libre final. La construcción requeriría geometría detallada de curvas verticales, espesores y un levantamiento de campo.

## Método

Se usó la demanda ajustada de 2026, con el transporte público y las paradas de la propuesta final. Se emparejaron cinco semillas con los mismos archivos de demanda por pareja. La simulación corre hasta t=5400 s, sin teletransporte por atasco. Los indicadores por tramos cubren t=900–4500 s. En las rampas, el indicador de recorrido por sentido es la suma de los tiempos medios de subida y bajada de SUMO, sin el tramo de tablero. La pérdida media de tiempo de red excluye la espera para ingresar al modelo. Las colas de la primera semilla se muestrean cada 5 s y se expresan como el mayor valor de los carriles del tramo en cada instante.

Los archivos geometria.csv y cruce_ejes.csv registran las comprobaciones geométricas. Los resultados principales se guardan en comparacion.csv, resultados_por_semilla.csv y colas_semilla_1.csv. Estas configuraciones son ensayos aislados de SUMO. La propuesta final vigente se mantiene como archivo de referencia.

## Resultados y decisión

| Indicador | Actual | Rampas alargadas | Tablero desplazado al sur |
| --- | ---: | ---: | ---: |
| Pendiente máxima de las rampas (%) | 15,00 | 9,95 | 10,66 |
| Llegadas medias de red a t=5400 s | 6.635,6 | 6.635,6 | 6.635,6 |
| Pérdida media de tiempo de red (s/veh) | 84,60 | 83,46 | 85,76 |
| Demora media de inserción (s/veh) | 3,30 | 4,17 | 2,98 |
| Recorrido en la aproximación de Fuerzas Armadas a nivel de norte a sur, entre límites fijos (s) | 49,48 | 59,20 | 57,80 |
| Tiempo medio de recorrido en el acceso de avenida Río (s) | 11,30 | 11,31 | 11,35 |
| Vehículos que salen de ambos tramos de tablero durante la hora analizada | 1.578,4 | 1.581,2 | 1.578,2 |
| Cola máxima en el tramo FA_3, primera semilla (m) | 56,01 | 72,54 | 68,01 |

Las tres configuraciones atendieron la misma demanda al cierre de cada réplica. Las rampas alargadas registraron menor pérdida media de tiempo de red que el tablero desplazado en las cinco parejas. Frente al distribuidor actual, redujeron esa pérdida en tres semillas y la aumentaron en dos. La diferencia media fue de −1,13 s/veh y la demora de inserción aumentó 0,86 s/veh. El paso elevado mantuvo un volumen horario similar. En ambos rediseños aumentó el tiempo de recorrido de la aproximación norte-sur de Fuerzas Armadas a nivel, aun al comparar dos tramos que juntos conservan sus límites externos. La cola de FA_3 se reporta como medida del tramo individual, cuyo extremo se desplaza entre configuraciones.

Se selecciona el alargamiento de rampas con tablero fijo como punto de partida para un anteproyecto revisado, por la menor pendiente máxima y la menor pérdida de tiempo de red entre las dos alternativas geométricas. El distribuidor actual conserva la mejor operación en la aproximación norte-sur a nivel. Antes de sustituirlo en la propuesta final se recomienda resolver el deterioro de ese acceso y comprobar el diseño y sus empalmes en campo. El ensayo conservó las clases vehiculares originales y no evalúa la incorporación de autobuses ni camiones al puente.
