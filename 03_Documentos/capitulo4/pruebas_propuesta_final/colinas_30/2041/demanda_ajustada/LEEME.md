# Colinas del Neverí con la demanda ajustada de 2041

Se ensayaron cinco semillas pareadas. El control usa la red sin avenida y su ciclo de 82 s. La variante emplea la red con la avenida a Colinas, la continuidad de ambos carriles hacia Fuerzas Armadas, el giro desde el carril interior y el ciclo de 84 s. Se reutilizan las redes generadas para el ensayo anterior y se usa como fuente la carpeta `01_Red_Y_Demanda/propuesta_final` de `SUMO-final-aforo-2026`, incluida la demanda `demanda_perozo_2041.rou.xml` ajustada con los aforos.

Cada pareja usa los mismos vehículos programados y horas de salida. Se selecciona el 30 % de los viajes livianos elegibles, redondeado por semilla. El grupo elegible corresponde a los viajes que pasan por Camino Real hacia Perrokero y terminan en el límite de Fuerzas Armadas. En ambos escenarios se les asigna el mismo destino exterior representativo de Colinas. La red con avenida desvía únicamente los seleccionados. Las continuaciones exteriores se representan mediante arcos agregados. La prueba cubre el sentido Camino Real a Colinas.

Los flujos y tiempos por acceso se miden entre los segundos 900 y 4.500. Los viajes completados y vehículos pendientes se observan al cierre en el segundo 5.400. Ejecutar `ejecutar.ps1` y luego `resumir.ps1`. El parámetro `-Fuente` permite indicar otra ubicación de la carpeta de insumos ajustados. Las redes de los ensayos anteriores se preparan según sus respectivos archivos LEEME.

## Resultados de cinco réplicas pareadas

| Indicador medio | Sin avenida | Avenida con ciclo de 84 s |
| --- | ---: | ---: |
| Viajes completados al cierre | 8.413,8 | 8.404,0 |
| Vehículos pendientes de ingresar al cierre | 268,2 | 256,6 |
| Vehículos todavía en la red al cierre | 856,8 | 878,2 |
| Flujo de Camino Real hacia Perrokero (veh/h) | 1.269,6 | 1.066,8 |
| Flujo por la avenida hacia Colinas (veh/h) | 0,0 | 260,2 |
| Tiempo en el acceso de la Costanera (s) | 48,22 | 59,85 |
| Pérdida media por vehículo reportada por SUMO (s) | 371,56 | 383,68 |
| Espera acumulada en el tramo medido antes de Perrokero (veh·s) | 11.518,79 | 15.340,77 |
| Tiempo del grupo seleccionado que completó en ambos escenarios (s) | 1.086,87 | 652,00 |

En promedio se seleccionaron 426,8 de 1.422,8 viajes elegibles. La comparación con la demanda ajustada arrojó 9,8 viajes completados menos en toda la red por réplica y un aumento de 11,63 s en el tiempo del acceso de la Costanera. Se registraron 202,8 veh/h menos desde Camino Real hacia Perrokero, con mayor espera acumulada en el tramo medido antes de Perrokero. Se registraron cero colisiones y teletransportes en las diez corridas. La reducción del tiempo del grupo seleccionado depende también de los recorridos exteriores esquemáticos.
