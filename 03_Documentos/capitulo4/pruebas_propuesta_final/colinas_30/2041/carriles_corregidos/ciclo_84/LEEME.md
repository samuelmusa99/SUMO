# Camino Real con ciclo de 84 s, horizonte 2041

Se compara la avenida a Colinas con los carriles corregidos y dos ciclos. En el ciclo de 82 s, los verdes son 28 s para Fuerzas Armadas, 20 s para El Ejército y 22 s para la Costanera. El ciclo de 84 s mantiene los dos primeros verdes y sube a 24 s el de la Costanera. Se mantienen el desfase configurado, la secuencia de fases, los 3 s de amarillo y 1 s de todo rojo por fase. Se verificó que el único cambio en el XML de la red es la duración de ese verde.

Se reutilizaron los archivos exactos de demanda y las semillas 1 a 5. Se mantiene el desvío del 30 % del conjunto de viajes elegibles, definido como supuesto de destino en la prueba original. Los tiempos por acceso se miden en los tramos inmediatos entre los segundos 900 y 4.500. Los viajes terminados y los vehículos pendientes de ingreso se cuentan al cierre, en el segundo 5.400.

Para reproducir los resultados, ejecutar `preparar.ps1`, después `ejecutar.ps1 -Semilla N -Verde 24` para las cinco semillas y finalmente `resumir.ps1`. La referencia de 82 s proviene de la prueba de la carpeta superior.

## Resultados promedio de cinco réplicas

| Indicador | Ciclo de 82 s | Ciclo de 84 s |
| --- | ---: | ---: |
| Tiempo en el acceso Costanera, s | 59,61 | 56,84 |
| Entradas al acceso Costanera, veh/h | 929,4 | 959,0 |
| Entradas al acceso Fuerzas Armadas, veh/h | 1.192,0 | 1.158,2 |
| Entradas al acceso El Ejército, veh/h | 1.314,2 | 1.262,0 |
| Viajes completados al cierre | 8.278,6 | 8.258,0 |
| Vehículos pendientes de ingresar al cierre | 2,2 | 3,4 |
| Pérdida media por vehículo reportada por SUMO, s | 356,19 | 351,19 |

El ciclo de 84 s reduce el tiempo en el acceso de la Costanera en 2,77 s y el tiempo perdido medio reportado por SUMO en 5,00 s. Se completan 20,6 viajes menos al cierre por réplica, aproximadamente el 0,25 %. Los dos planes tienen un desempeño próximo en terminación de viajes. Se registraron cero colisiones y teletransportes.
