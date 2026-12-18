# Verificación de las recomendaciones del corredor

## Perrokero

Se midió el eje de los cuatro tramos inclinados en la red de la propuesta final. Cada uno salva 6 m en unos 40 m horizontales. Al conservar la cota del tablero y el alineamiento horizontal, un tramo al 10 % requiere 60 m y uno al 8 % requiere 75 m. La proyección se midió desde el extremo del tablero hasta el centro del nodo extremo de cada rampa. Es un filtro geométrico sobre la red digital, con independencia de la longitud física disponible y de las curvas verticales.

| Rampa | Tablero a nodo (m) | Rebase del nodo al 10 % (m) | Rebase del nodo al 8 % (m) |
| --- | ---: | ---: | ---: |
| Subida hacia el norte | 65,36 | Quedan 5,36 antes del nodo | 9,64 |
| Subida hacia el sur | 48,00 | 12,00 | 27,00 |
| Bajada hacia el norte | 47,97 | 12,03 | 27,03 |
| Bajada hacia el sur | 47,86 | 12,14 | 27,14 |

Para reducir las pendientes de las cuatro rampas hay que diseñar empalmes o un perfil nuevo. Las dos bajadas desembocan en nodos que reciben también el tránsito de la intersección a nivel. Extender allí la sección elevada sin modificar la conexión supondría hacer converger corrientes a cotas diferentes. El puente actual admite vehículos privados, turismos, taxis y eléctricos según las clases asignadas en SUMO. El comportamiento de autobuses y camiones sobre el puente queda fuera del alcance de esa configuración. Se requiere el levantamiento para comprobar cotas, gálibo, espacio de empalme y alternativas de rasante. El filtro no establece pendientes de diseño.

## Bissau

Se revisaron cinco semillas de la propuesta final para 2026 con la parada trasladada y cinco del control 2041 sin avenida. Se midió la trayectoria desde la salida del tramo anterior al acceso hasta el final del tramo de entrada a Bissau para vehículos procedentes de Lechería. La media de las cinco medias pasó de 61,95 a 261,42 s. El tiempo incluye el recorrido por el tramo de aproximación habilitado en el modelo y la entrada. No equivale a la demora de control del giro.

Para las salidas de 2026 se midió el intervalo desde la salida programada hasta el fin de salida_bissau_1, con la espera de inserción incluida. Se observaron 246 viajes hacia Barcelona y 268 hacia Lechería en cinco corridas. Las medias por semilla promediaron 364,65 s y 290,13 s, respectivamente. En 2041 se contrastó la cohorte programada entre 900 y 4500 s con los itinerarios que registran el cruce. De 765 salidas programadas, el archivo de viajes registró 31 vehículos que lograron insertarse antes de los 5400 s. Los itinerarios conservados permiten confirmar cuatro cruces del acceso dentro de esa cohorte. Ese valor es un mínimo documentado, porque la cobertura de itinerarios para viajes inconclusos es parcial. En el ingreso desde Lechería se programaron 524 viajes, se insertaron 500 y se confirmó el ingreso a Bissau en 431 itinerarios.

En la primera semilla, la cola máxima en el tramo de almacenamiento de la salida residencial fue 38,58 m en 2026 y 41,42 m en 2041, frente a 41,56 m de longitud modelada. El hallazgo apunta a revisar la descarga del acceso y su conexión con la Costanera. La sola descongestión del carril principal no demuestra una mejora de la salida, y la prueba del horizonte futuro debe informar los viajes pendientes además de los tiempos de quienes completaron la maniobra.

## Camino Real y Colinas

El ensayo bidireccional de 2041 con los carriles corregidos, el mejor reparto de verdes para la Costanera entre los comparados y el ciclo de 84 s completó 61,8 viajes menos por réplica que su control. El tiempo en el acceso de la Costanera aumentó 11,22 s. Se mantiene el escenario sin avenida como referencia de evaluación. Una estimación nueva de captación requiere demanda de origen y destino en ambos sentidos. La demanda del experimento fue un supuesto explícito para comparar configuraciones.

## Fernández Padilla

La prueba pareada de 2026 mostró 3,43 s menos en el tramo de El Ejército y 29,87 s más por viaje de transporte público. La pérdida de tiempo de red cambió −0,21 s/veh. Se mantiene la bahía en la propuesta final de 2026 por la mejora local. El efecto operacional y la cobertura peatonal son cuestiones distintas y esta última requiere comprobación de campo.

## CC Paos

Se realizaron cinco comparaciones pareadas con demanda ajustada de 2041, en la red de referencia sin avenida a Colinas. Se conservó el plan de 66 s en el control. En la variante, el primer verde, que sirve los movimientos de Madre Vieja, se amplió de 10 a 14 s. Los demás intervalos conservaron su duración. El tiempo de ciclo pasó a 70 s.

| Indicador | 66 s | 70 s |
| --- | ---: | ---: |
| Vehículos que salieron del tramo Madre Vieja entre t=900 y 4500 s | 607,6 | 733,6 |
| Tiempo estimado de recorrido por el tramo Madre Vieja (s) | 642,20 | 298,43 |
| Llegadas de red al cierre de la corrida | 8.432,8 | 8.503,8 |
| Pérdida de tiempo media de SUMO en la red (s) | 367,56 | 336,62 |
| Vehículos pendientes de inserción al cierre | 314,4 | 351,2 |
| Tiempo estimado de recorrido en el acceso desde Lechería hacia Camino Real (s) | 53,41 | 56,46 |

El ciclo de 70 s mejoró la descarga de Madre Vieja y redujo la pérdida de tiempo de red en las cinco semillas. Las llegadas aumentaron en cuatro semillas. A la vez, los pendientes de inserción aumentaron 36,8 por réplica en promedio. Entre los viajes privados, 179 pendientes adicionales de las cinco corridas correspondieron al origen Lechería. La cola máxima de Madre Vieja en la primera semilla pasó de 910,92 m a 348,50 m frente a 911,06 m de tramo modelado. El resultado favorece incluir 70 s como alternativa de operación futura para 2041, con su efecto en la entrada desde Lechería. La prueba no modifica el plan final de 2026 ni la referencia de 66 s usada en los cuadros previos. La pérdida de tiempo de SUMO se interpreta junto con los vehículos que no pudieron insertarse.

## Archivos

Los cuadros de respaldo son rampas_perrokero.csv, bissau_movimientos.csv, colas_locales_semilla_1.csv y los tres CSV de CC Paos. Los scripts auditar.py y auditar_rampas.py extraen la evidencia de las corridas previas y la red vigente. El ensayo nuevo se reproduce con probar_paos.py y resumir_paos.py.
