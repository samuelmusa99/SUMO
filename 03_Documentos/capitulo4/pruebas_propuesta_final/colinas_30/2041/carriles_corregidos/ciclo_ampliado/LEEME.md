# Camino Real con ciclos de 86 y 88 s, horizonte 2041

Se ensayan dos ciclos semafóricos con la avenida hacia Colinas y los carriles corregidos. En los tres planes se mantienen 28 s de verde para Fuerzas Armadas, 20 s para avenida El Ejército y 3 s de amarillo más 1 s de todo rojo en cada fase. Se mantienen la secuencia, los giros autorizados y el desfase configurado. El cambio de duración del ciclo altera la relación temporal con los semáforos vecinos.

| Plan | Ciclo | Fuerzas Armadas | El Ejército | Costanera |
| --- | ---: | ---: | ---: | ---: |
| Referencia | 82 s | 28 s | 20 s | 22 s |
| Alternativa 1 | 86 s | 28 s | 20 s | 26 s |
| Alternativa 2 | 88 s | 28 s | 20 s | 28 s |

Se conservan los mismos vehículos y las mismas horas de salida de cada una de las cinco semillas. El desvío es el mismo 30 % de los viajes elegibles hacia Colinas, definidos por el supuesto de destino de la prueba anterior. La red exterior se representa mediante los mismos arcos agregados. La prueba cubre el sentido Camino Real hacia Colinas.

Los tiempos de los accesos corresponden a los tramos inmediatos medidos entre los segundos 900 y 4.500. Los viajes completados y los vehículos pendientes de ingresar se cuentan al cierre en el segundo 5.400.

Ejecutar `preparar.ps1` para generar las variantes. Ejecutar `ejecutar.ps1 -Semilla N -Verde V` para las semillas 1 a 5 y los verdes 26 y 28. `resumir.ps1` consolida los resultados y usa como referencia la avenida con los carriles corregidos y ciclo de 82 s.

## Promedios de cinco réplicas pareadas

| Indicador | 82 s | 86 s | 88 s |
| --- | ---: | ---: | ---: |
| Tiempo en el acceso Costanera, s | 59,61 | 54,60 | 53,52 |
| Vehículos que entran al acceso Costanera por hora | 929,4 | 986,6 | 987,4 |
| Vehículos que entran al acceso Fuerzas Armadas por hora | 1.192,0 | 1.126,2 | 1.102,6 |
| Vehículos que entran al acceso El Ejército por hora | 1.314,2 | 1.250,4 | 1.218,2 |
| Viajes completados al cierre | 8.278,6 | 8.211,6 | 8.151,0 |
| Vehículos pendientes de ingresar al cierre | 2,2 | 17,2 | 37,8 |
| Tiempo perdido medio por vehículo reportado por SUMO, s | 356,19 | 344,50 | 341,65 |

Los dos ciclos más largos redujeron el tiempo de paso en la Costanera en las cinco semillas. El ciclo de 86 s completó 67 viajes menos en promedio y el de 88 s completó 128 menos. La caída ocurrió en cuatro de cinco semillas con 86 s y en cinco de cinco con 88 s. Los otros accesos conservan sus segundos de verde por ciclo, pero reciben menos ciclos por hora. El indicador medio de pérdida de tiempo de SUMO disminuyó, mientras que aumentaron los vehículos sin completar el recorrido al corte. Se registraron cero colisiones y teletransportes en los diez ensayos nuevos.
