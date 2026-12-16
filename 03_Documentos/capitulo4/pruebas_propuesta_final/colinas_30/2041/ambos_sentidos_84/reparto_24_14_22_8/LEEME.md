# Reparto alternativo de 84 s para Camino Real. Horizonte 2041

Cinco réplicas con la misma red bidireccional y los mismos archivos de salida programada y desvío del 30 % de los elegibles por sentido. El plan anterior repartía 24, 16, 18 y 10 s de verde a Fuerzas Armadas, El Ejército, Costanera y Colinas, respectivamente. El nuevo reparto es 24, 14, 22 y 8 s. Cada fase conserva 3 s de amarillo y 1 s de todo rojo. El ciclo dura 84 s. Se verificó que las tres duraciones de verde son las únicas diferencias entre los XML de las redes con avenida.

La comparación principal es entre los dos repartos de 84 s. Se incluye como referencia el control pareado sin avenida y con ciclo de 82 s del ensayo bidireccional. Los accesos se miden en la hora de análisis y los viajes completados se cuentan al segundo 5.400. Las rutas exteriores son esquemáticas y los desvíos representan un supuesto de asignación.

Para reproducir el ensayo, ejecutar primero la prueba bidireccional de la carpeta superior. Ejecutar `preparar.ps1`, `ejecutar.ps1 -Semilla N` para las semillas 1 a 5 y `resumir.py`.

## Resultados promedio

| Indicador | Sin avenida | 84 s anterior | 84 s nuevo |
| --- | ---: | ---: | ---: |
| Tiempo en acceso Costanera (s) | 47,32 | 71,17 | 58,54 |
| Tiempo en acceso El Ejército (s) | 37,79 | 49,75 | 58,46 |
| Tiempo en el tramo de llegada desde Colinas (s) | — | 84,85 | 144,95 |
| Flujo en Costanera hacia Camino Real (veh/h) | 855,0 | 803,2 | 914,8 |
| Viajes completados al cierre | 8.249,0 | 8.027,0 | 8.187,2 |
| Vehículos pendientes de ingresar al cierre | 371,6 | 548,8 | 603,2 |
| Tiempo perdido medio reportado por SUMO (s) | 427,95 | 426,49 | 396,41 |
| Flujo hacia Colinas por la avenida (veh/h) | — | 222,6 | 235,2 |
| Flujo por el tramo de llegada desde Colinas (veh/h) | — | 320,4 | 320,2 |

La Costanera mejoró y se completaron más viajes en las cinco réplicas frente al reparto bidireccional anterior. Frente al control sin avenida se completaron 61,8 viajes menos en promedio, con dos semillas favorables al reparto nuevo. El tiempo perdido medio de SUMO se calcula sobre vehículos insertados y se interpreta junto con la demanda pendiente de ingreso. Se registraron cero colisiones y teletransportes en las cinco corridas nuevas.
