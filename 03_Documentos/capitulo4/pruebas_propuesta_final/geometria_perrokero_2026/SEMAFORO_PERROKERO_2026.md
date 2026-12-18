# Ajuste semafórico de Perrokero con rampas alargadas en 2026

El ajuste se aplica en la intersección Fuerzas Armadas–avenida Río, con la geometría de rampas alargadas y el tablero fijo. Se conservan los carriles, las conexiones, la demanda ajustada, las bahías de transporte público y los programas de las demás intersecciones. Los cuatro intervalos de amarillo conservan 3 s cada uno y se mantienen los estados y el orden de las fases. El control es el distribuidor actual y se conserva el escenario de rampas alargadas con el programa original para atribuir el efecto del ajuste.

| Configuración | Ciclo (s) | Fuerzas Armadas norte a sur (s) | Acceso residencial (s) | Fuerzas Armadas sur a norte (s) | Avenida Río (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Actual o rampas alargadas sin ajuste | 120 | 33 | 20 | 25 | 30 |
| Redistribución dentro del ciclo | 120 | 37 | 20 | 25 | 26 |
| Extensión del ciclo | 124 | 37 | 20 | 25 | 30 |

Los escenarios se comparan por cinco semillas pareadas. Los tiempos, las esperas acumuladas y el número de salidas de tramos se miden en la ventana t=900–4500 s. El indicador del acceso norte-sur a nivel suma los tiempos medios de FA_3_antes y FA_3 para conservar sus límites externos entre geometrías. Incluye los vehículos que usan el acceso, también los que realizan giros. La pérdida de tiempo de red excluye la espera previa a la inserción, que se informa separadamente. Las llegadas se cuentan hasta t=5400 s. Las colas se observan cada 5 s en la primera semilla y el máximo corresponde al tramo identificado. El empalme intermedio se desplaza entre la geometría actual y la de rampas alargadas.

Los scripts probar_semaforo.py y resumir_semaforo.py reproducen el ensayo y preparan los CSV. El programa oficial se mantiene como control.

## Resultados

| Indicador | Distribuidor actual | Rampas alargadas, plan original | Rampas alargadas, ciclo de 120 s redistribuido | Rampas alargadas, ciclo de 124 s |
| --- | ---: | ---: | ---: | ---: |
| Recorrido de norte a sur a nivel, entre límites fijos (s) | 49,48 | 59,20 | 45,89 | 48,88 |
| Recorrido por el acceso de avenida Río (s) | 11,30 | 11,31 | 14,22 | 12,00 |
| Recorrido por el acceso de Fuerzas Armadas sur a norte (s) | 43,27 | 43,40 | 44,72 | 46,03 |
| Recorrido por la salida residencial (s) | 52,11 | 52,10 | 52,82 | 55,45 |
| Pérdida de tiempo de red por vehículo (s) | 84,60 | 83,46 | 86,45 | 82,54 |
| Llegadas por réplica | 6.635,6 | 6.635,6 | 6.635,6 | 6.635,6 |

Ambos ajustes redujeron el tiempo del acceso norte-sur en las cinco semillas frente a las rampas sin ajuste. El ciclo de 120 s redistribuido favoreció más al acceso objetivo, pero elevó el tiempo de avenida Río y la pérdida media de tiempo de la red respecto al distribuidor actual. El ciclo de 124 s redujo el tiempo del acceso norte-sur en 10,32 s respecto a las rampas alargadas sin ajuste y lo dejó 0,60 s por debajo del distribuidor actual en promedio. También redujo 2,06 s/veh la pérdida de tiempo de red respecto al distribuidor actual en promedio, con reducción en tres semillas y aumento en dos. Los cuatro escenarios atendieron la misma demanda en cada réplica.

En la primera semilla, con 124 s la cola media en FA_3 se redujo de 37,46 a 32,04 m respecto a las rampas sin ajuste. La cola máxima del tramo pasó de 72,54 a 73,01 m. En FA_3_antes, la cola máxima se redujo de 30,34 a 23,85 m. Los resultados locales de cola corresponden a una semilla y no se agregan entre tramos.

Se recomienda continuar el anteproyecto con rampas alargadas y ciclo de 124 s como el compromiso más equilibrado de las opciones probadas. Avenida Río aumentó 0,70 s, Fuerzas Armadas sur-norte 2,76 s y la salida residencial 3,34 s de tiempo de recorrido respecto al distribuidor actual. El mayor verde norte-sur compensa, en promedio, el incremento de tiempo que había provocado el alargamiento de las rampas en ese acceso. Queda pendiente evaluar el perfil de anteproyecto en campo y, si se selecciona para 2041, comprobar el programa con la demanda de ese horizonte.
