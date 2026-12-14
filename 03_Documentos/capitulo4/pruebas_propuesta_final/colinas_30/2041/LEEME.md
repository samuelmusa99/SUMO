# Enlace Camino Real–Colinas del Neverí, horizonte 2041

Prueba exploratoria de desvío en sentido Camino Real a Colinas, sobre el paquete de propuesta final 2041. Los dos escenarios reciben las mismas salidas programadas, tipos de vehículo y destinos dentro de cada semilla. Se conserva el transporte público.

La demanda original no desagrega Colinas del Neverí. Para ensayar el mecanismo se supone que los viajes livianos que salen de Camino Real hacia Perrokero y terminan en el límite de Fuerzas Armadas representan el conjunto potencial con destino a Colinas. Todos esos viajes se prolongan al mismo nodo de destino, incluyendo los que mantienen el recorrido existente. Se selecciona aleatoriamente el 30 % de ese conjunto, redondeado al vehículo más próximo por réplica. Solo en el escenario con avenida ese grupo utiliza el nuevo enlace. Esta asignación es un supuesto de sensibilidad y no mide cuántos viajes reales tienen ese destino.

La continuación exterior por el trayecto actual se representa con un arco agregado de 2.200 m a 40 km/h desde el límite de Fuerzas Armadas. En la alternativa se reutiliza el brazo de 427 m y se agrega una continuación esquemática de 650 m a 50 km/h hasta el destino común. Son longitudes y velocidades de modelación para la prueba, sin calibración exterior. Una parte del ahorro del grupo desviado proviene directamente de este supuesto. El escenario excluye demanda entrante desde Colinas y usa el mismo ciclo de 82 s en Camino Real, reservando el giro hacia Colinas dentro de las fases de los accesos existentes.

La hora de análisis de los tramos es 900–4.500 s, con cierre a los 5.400 s. El conteo hacia Perrokero corresponde a las entradas al tramo que sale de Camino Real en esa dirección. La pérdida de tiempo de accesos se mide en los tres tramos inmediatos de aproximación a Camino Real y se expresa en vehículo-segundos. La comparación de tiempos del grupo desviado usa únicamente los mismos viajes completados en ambos escenarios y suma la espera de inserción al tiempo en red.

Se puede reproducir la prueba con `ejecutar.ps1` desde PowerShell con SUMO y netconvert disponibles.

## Resultados de cinco réplicas pareadas

| Indicador | Sin avenida | Con avenida |
| --- | ---: | ---: |
| Viajes que completaron el recorrido al cierre | 8.152 | 7.425 |
| Vehículos pendientes de ingresar al cierre | 23 | 536 |
| Flujo de Camino Real hacia Perrokero en la hora de análisis, veh/h | 1.285 | 861 |
| Entradas a la avenida en la hora de análisis, veh/h | 0 | 217 |
| Tiempo medio en el acceso de la Costanera a Camino Real, s | 49,1 | 89,3 |
| Pérdida acumulada en los tres accesos inmediatos de Camino Real, veh·s | 97.977 | 110.648 |
| Tiempo medio del grupo desviado entre viajes que finalizaron en ambos escenarios, min | 15,0 | 15,4 |

En promedio se asignaron 419 de 1.396 viajes elegibles a la avenida. En las cinco réplicas disminuyó el flujo hacia Perrokero, aumentó el tiempo en el acceso de la Costanera y se completaron menos viajes. Los 424 veh/h menos hacia Perrokero incluyen el efecto de la menor admisión a la red. El uso medido de la avenida fue de 217 veh/h. Se registraron cero colisiones y teletransportes en los diez ensayos.

El giro de la Costanera hacia Colinas se habilitó desde un solo carril compartido con el movimiento de frente. El tiempo en ese acceso aumentó aun conservando la secuencia semafórica de los giros existentes. El resultado aplica a la configuración probada y permite justificar una variante que corrija la asignación de carril y evalúe el verde del acceso antes de concluir sobre la obra.

Ejecutar `resumir.ps1` después de las réplicas genera `comparacion_2041.csv` con los valores por semilla.
