# Avenida a Colinas en ambos sentidos con demanda ajustada 2041

Comparación de cinco semillas pareadas. El control sin avenida conserva el ciclo de 82 s. La alternativa conserva los carriles corregidos y utiliza un ciclo de 84 s con cuatro fases protegidas. Los verdes son 24 s para Fuerzas Armadas, 16 s para El Ejército, 18 s para Costanera y 10 s para la entrada desde Colinas. Cada fase tiene 3 s de amarillo y 1 s de todo rojo. Se ensaya el efecto conjunto de la avenida y el reparto de verde.

La demanda ajustada carece de orígenes y destinos desagregados para Colinas. Para cada sentido se asigna a la avenida el 30 % de un conjunto elegible, redondeado por semilla. Se conserva el criterio anterior en sentido hacia Colinas. Para el regreso se consideran elegibles los vehículos livianos que ingresaban desde el extremo de Fuerzas Armadas, llegaban a Camino Real y seguían a La Costanera o El Ejército. Esos viajes parten desde el mismo nodo exterior de Colinas en los dos escenarios. En el control recorren la continuación exterior de 2.200 m y Fuerzas Armadas. En la alternativa, los seleccionados usan la continuación exterior de 650 m y el brazo de la avenida en proyección. Los arcos exteriores son esquemáticos y el reparto se trata como supuesto.

Se reutilizan los mismos archivos de demanda ajustada, semillas y horas de salida. Los flujos se miden entre 900 y 4.500 s y las llegadas se cuentan al cierre en 5.400 s. Ejecutar `preparar.ps1`, `ejecutar.ps1` y `resumir.ps1` en ese orden. La preparación reutiliza las redes de las pruebas anteriores.

## Promedios de cinco réplicas

| Indicador | Sin avenida | Avenida bidireccional y ciclo de 84 s |
| --- | ---: | ---: |
| Viajes completados al cierre | 8.249,0 | 8.027,0 |
| Vehículos pendientes de ingresar al cierre | 371,6 | 548,8 |
| Flujo por la avenida hacia Colinas (veh/h) | 0,0 | 222,6 |
| Flujo por la avenida desde Colinas (veh/h) | 0,0 | 320,4 |
| Flujo de Camino Real hacia Perrokero (veh/h) | 1.271,6 | 943,0 |
| Tiempo en el acceso Costanera a Camino Real (s) | 47,32 | 71,17 |
| Espera acumulada en el tramo medido antes de Perrokero (veh·s) | 11.405,60 | 6.715,23 |
| Llegadas del grupo elegido para el sentido desde Colinas, por réplica | 329,2 | 390,2 |

Se seleccionaron 390,2 de 1.300,6 viajes elegibles en sentido Colinas a Camino Real y 426,8 de 1.422,8 en sentido contrario. La avenida atendió 543,0 veh/h entre ambos sentidos y se completaron 222 viajes menos por réplica en la red. Se registraron cero colisiones y teletransportes. El control bidireccional tiene un origen esquemático común en Colinas para los candidatos del viaje de regreso. Las cifras se comparan con su control pareado.
