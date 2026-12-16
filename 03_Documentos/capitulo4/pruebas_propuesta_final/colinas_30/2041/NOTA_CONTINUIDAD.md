# Nota para retomar la tesis

## Recomendación para el horizonte 2041

Evaluar en el anteproyecto la avenida en proyección entre Camino Real y Colinas del Neverí, con ambos carriles habilitados hacia Fuerzas Armadas, giro hacia Colinas desde el carril interior compartido y conservación del acceso independiente a Camino Real. El ciclo seleccionado como compromiso es de 84 s: 28 s de verde para Fuerzas Armadas, 20 s para El Ejército y 24 s para la Costanera. Cada fase tiene 3 s de amarillo y 1 s de todo rojo.

El 30 % es la proporción asignada a la avenida dentro del conjunto de viajes elegibles. La elegibilidad se aproxima mediante viajes livianos que salían de Camino Real hacia Perrokero y terminaban en el límite de Fuerzas Armadas. La conexión exterior es esquemática y la prueba cubre el sentido Camino Real hacia Colinas. Se conservaron la demanda programada y las salidas por réplica.

## Capítulo IV. Resultados

| Promedio de cinco réplicas | Sin avenida | Avenida, carriles corregidos y ciclo de 84 s |
| --- | ---: | ---: |
| Viajes completados al cierre | 8.151,8 | 8.258,0 |
| Vehículos pendientes de ingresar | 23,0 | 3,4 |
| Flujo de Camino Real hacia Perrokero (veh/h) | 1.284,8 | 1.129,8 |
| Flujo por la avenida a Colinas (veh/h) | — | 281,6 |
| Tiempo en el acceso de la Costanera (s) | 49,10 | 56,84 |

Se completaron 106,2 viajes más (+1,30 %) y salieron 155 veh/h menos hacia Perrokero (−12,06 %). El tiempo de recorrido en el acceso de la Costanera aumentó 7,74 s frente al escenario sin avenida. Distinguir el tiempo de recorrido del acceso de la demora total de la intersección.

## Capítulo V. Justificación

Con la avenida y la misma geometría, pasar de 82 a 84 s reduce 2,77 s el tiempo en el acceso Costanera y 5 s el tiempo perdido medio reportado por SUMO. Se completan 20,6 viajes menos (~0,25 %). El plan de 84 s se recomienda como compromiso y el de 82 s es la referencia si se prioriza el total de viajes completados. Los planes de 86 y 88 s redujeron más el tiempo en la Costanera, con una disminución mayor en los viajes completados.

Para proyecto definitivo, verificar en campo la proporción de viajes con destino a Colinas y el almacenamiento del carril compartido para el giro. Presentar como alternativa de planificación 2041 bajo los supuestos evaluados.

## Archivos para continuar

- [Comparación con el escenario sin avenida](carriles_corregidos/comparacion_2041.csv)
- [Comparación de 82 y 84 segundos](carriles_corregidos/ciclo_84/comparacion_2041.csv)
- [Repartos de verde con ciclo de 82 segundos](carriles_corregidos/semaforizacion/LEEME.md)
- [Pruebas con ciclos de 86 y 88 segundos](carriles_corregidos/ciclo_ampliado/LEEME.md)

Siguiente paso: incorporar el cuadro y el análisis en el capítulo IV, insertar la recomendación en el capítulo V y ajustar la numeración al documento de tesis.

## Revisión de coherencia de los capítulos IV y V

Versiones de Word en TRABAJO DE GRADO: capítulo IV terminado en REORGANIZADO - PAGINADO y capítulo V terminado en REFERENCIAS ACTUALIZADAS. En la revisión de Word se verificaron los 20 cuadros con título y fuente en la misma página. El capítulo V remite al Cuadro 4.17 para Colinas. El próximo trabajo consiste en revisar las observaciones de esta auditoría antes de cerrar la versión para el tutor.

- Se cotejaron 142 celdas de la base y de los cuadros comparativos de 2026 y 2041 con los resúmenes de SUMO. Las 142 coincidieron. También se verificaron el ajuste de los siete movimientos (diferencia absoluta media de 63,5 a 10,7 veh/h) y las diferencias pareadas del ensayo de Colinas.
- Prioridad. El Cuadro 4.17 es un ensayo pareado con su propio control. El archivo de demanda de ese ensayo suma aproximadamente 6.904 veh/h en los flujos durante la hora analizada. El de la propuesta final ajustada suma aproximadamente 7.537 veh/h en esos flujos e incluye el flujo específico de galpones. Presentar Colinas como ensayo complementario o repetir sin avenida y con avenida de 84 s con la demanda ajustada antes de recomendarla como parte de la propuesta final.
- Cuadro 4.17. Distinguir la reducción de 155 veh/h desde Camino Real hacia Perrokero del aumento de espera acumulada en el tramo medido antes de Perrokero. Los 106,2 viajes completados adicionales corresponden al ensayo pareado. El ciclo de 84 s es un compromiso operativo bajo los supuestos evaluados.
- Clarificar indicadores. El NDS F en cruces sin semáforo corresponde al acceso secundario crítico. El promedio global mide otros movimientos además de ese acceso. El porcentaje atendido se limita a 100 % en el procesamiento. V/C usa capacidad de referencia y debe interpretarse con descarga y cola. Distinguir los viajes registrados por hora de salida de las llegadas al cierre del ensayo Colinas.
- Aspectos para discusión. La menor demora media de la propuesta final frente a Peroza en 2041 es una diferencia pequeña respecto a la dispersión. La simulación evalúa la operación del distribuidor y quedan verificaciones geométricas de rampas, rasante y gálibo. Documentar el factor de recuperación de 1,50 como supuesto y los aforos breves como respaldo del ajuste local.
- Pendientes. Conciliar el capítulo III con el trabajo de campo observacional y los ensayos en SUMO, usando la versión corregida de los capítulos I–III. Completar cómputos métricos y precios unitarios para estimar costos. Revisar qué valor del movimiento GD3 de Estanga y Savignani entra a la demanda, dado que el antecedente presenta 190 y 603 veh/h en cuadros distintos.

## Pendiente: traslado de la parada de Camino Real a Fernández Padilla

- La propuesta final de referencia para 2041 conserva el ciclo de 82 s en Camino Real y deja la avenida a Colinas como alternativa futura. Versiones vigentes en TRABAJO DE GRADO: CAPITULO IV - RESULTADOS - DEMANDA AJUSTADA 2041.docx y CAPITULO V - CONCLUSIONES Y RECOMENDACIONES - DEMANDA AJUSTADA 2041.docx. El Cuadro 4.17 y su fuente quedaron juntos en la página 23 y se verificó la referencia del capítulo V.
- El croquis y la vista aérea conceptual están guardados en TRABAJO DE GRADO. La figura PROPUESTA PARADAS DE BUS PUERTO GUAICA.jpg, en TRABAJO DE CAMPO, muestra la ubicación propuesta en Fernández Padilla. La descripción de 20 m más dos cuñas de 15 m suma 50 m. Verificar la cota de 30 m que aparece en el dibujo y el espacio disponible.
- Control SUMO: mantener la bahía de Puerto Guaica (bs_0) y la parada de Camino Real sobre ejercito4_0 (bs_1). La variante traslada bs_1 a una bahía lateral en Fernández Padilla, en el sentido de los servicios de Lechería hacia El Ejército. Verificar que esos vehículos puedan usarla antes de girar y que exista acceso peatonal.
- Para retomar: comparar control y traslado con la misma demanda, semillas, itinerarios y tiempos de detención. Medir cola y tiempo de recorrido en Camino Real, además del tiempo de reincorporación del autobús. La variante está planteada y pendiente de simular.
