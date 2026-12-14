# Avenida en proyección con los carriles corregidos

La variante 2041 mantiene la curva independiente de la Costanera a la entrada de Camino Real. En el cruce previo, ambos carriles de la Costanera conservan su continuidad hacia Fuerzas Armadas. En el semáforo, ambos siguen conectados hacia Fuerzas Armadas y solo el carril interior permite además girar a Colinas. Se verificó que todas las demás conexiones entre carriles exteriores se conservaron y que el giro corregido mantiene el verde, el amarillo y el rojo de la prueba anterior. El ciclo sigue siendo de 82 s.

Los cinco ensayos reutilizan los archivos de demanda con avenida de la prueba anterior. Estos conservan los mismos vehículos, horas de salida, orígenes y destinos que sus controles pareados, con la misma selección del 30 % de viajes elegibles. El control es el escenario original sin avenida, que conserva su geometría. La comparación mide el efecto conjunto de la avenida y los ajustes de continuidad de carril. La comparación con la avenida anterior ayuda a identificar el efecto de corregir esas conexiones.

El extremo exterior se representa con los mismos arcos agregados de la prueba anterior. Los aforos no identifican cuáles de los viajes que terminan en Fuerzas Armadas continúan a Colinas, por lo que la elegibilidad se basa en un supuesto. Se ensaya el sentido Camino Real hacia Colinas.

Para reproducir los resultados, generar primero la prueba de la carpeta superior. Ejecutar `preparar_red.ps1`, lanzar `ejecutar.ps1 -Semilla N` para las semillas 1 a 5 y ejecutar `resumir.ps1`.

## Resultados promedio de cinco réplicas

| Indicador | Sin avenida | Avenida con carriles corregidos |
| --- | ---: | ---: |
| Viajes completados al cierre | 8.152 | 8.279 |
| Vehículos pendientes de ingreso al cierre | 23 | 2 |
| Flujo de Camino Real hacia Perrokero en la hora de análisis, veh/h | 1.285 | 1.119 |
| Flujo hacia Colinas por la avenida en la hora de análisis, veh/h | 0 | 277 |
| Tiempo medio en el acceso Costanera a Camino Real, s | 49,1 | 59,6 |
| Pérdida acumulada en los tres accesos inmediatos de Camino Real, veh·s | 97.977 | 109.933 |
| Tiempo medio perdido por vehículo reportado por SUMO, s | 357,2 | 356,2 |
| Tiempo del mismo grupo de viajes desviados que finalizó en ambos casos, min | 16,9 | 9,7 |
| Espera acumulada en el tramo medido antes de Perrokero, veh·s | 9.454 | 14.152 |

En las cinco semillas se completaron más viajes, pasó menos tránsito hacia Perrokero y aumentó el tiempo en el acceso Costanera a Camino Real. La pérdida media por vehículo de la red cambió aproximadamente 1 s, y la espera aumentó en el tramo medido antes de Perrokero pese a la reducción del caudal desde Camino Real. La avenida anterior completaba 7.425 viajes y registraba 89,3 s en el acceso Costanera. Con los carriles corregidos se obtuvieron 8.279 viajes completados y 59,6 s en ese acceso. Los diez ensayos de la comparación registraron cero colisiones y cero teletransportes.
