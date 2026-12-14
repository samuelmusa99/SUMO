# Ajuste de semaforización de Camino Real con la avenida a Colinas, 2041

Se compara la avenida con carriles corregidos y el plan semafórico original contra dos repartos alternativos. Las tres configuraciones utilizan el mismo ciclo de 82 s y el mismo orden de fases. Cada fase tiene 3 s de amarillo y 1 s de todo rojo. El desfase y los movimientos permitidos permanecen iguales en las tres configuraciones.

| Plan | Fuerzas Armadas | Avenida El Ejército | Costanera |
| --- | ---: | ---: | ---: |
| Plan original con avenida | 28 s | 20 s | 22 s |
| Costanera 26 s | 24 s | 20 s | 26 s |
| Costanera 28 s | 22 s | 20 s | 28 s |

Los ensayos reutilizan las cinco demandas y asignaciones exactas de desvío de la prueba anterior. Se conservan la geometría de los carriles corregidos, el ramal independiente a Camino Real, la representación simplificada de la conexión exterior y el supuesto de desviar el 30 % de los viajes elegibles en sentido Camino Real hacia Colinas. No circula demanda desde Colinas hacia Camino Real.

El tiempo medio en cada acceso corresponde al tramo medido entre los segundos 900 y 4.500. La pérdida de tiempo acumulada corresponde a los tres accesos inmediatos a Camino Real. Los viajes completados y vehículos pendientes se cuentan al cierre en el segundo 5.400.

Ejecutar `preparar.ps1` para generar las variantes y `ejecutar.ps1 -Semilla N -Verde V` para cada combinación de las semillas 1 a 5 y los verdes 26 y 28. Ejecutar `resumir.ps1` para consolidar los indicadores.

## Resultados de cinco réplicas por plan

| Indicador | Costanera 22 s | Costanera 26 s | Costanera 28 s |
| --- | ---: | ---: | ---: |
| Tiempo medio en acceso Costanera, s | 59,61 | 55,91 | 54,46 |
| Ingresos al acceso Costanera, veh/h | 929 | 964 | 976 |
| Ingresos al acceso Fuerzas Armadas, veh/h | 1.192 | 1.012 | 927 |
| Viajes completados al cierre | 8.279 | 8.076 | 7.936 |
| Vehículos pendientes de ingreso al cierre | 2 | 157 | 267 |
| Tiempo perdido medio por vehículo reportado por SUMO, s | 356,19 | 351,73 | 363,79 |

Aumentar el verde a la Costanera mejora su tiempo de paso y eleva el flujo en ese acceso. Al quitar verde a Fuerzas Armadas, ese acceso atiende menos vehículos y cae la cantidad de viajes completados en la red. El plan original de 22 s sigue siendo el mejor de los tres para completar viajes y minimizar la demanda pendiente de ingresar. El ajuste a 26 s registró una colisión y un teletransporte en la semilla 3, en la salida de Madre Vieja. Los otros ensayos no registraron esos eventos.
