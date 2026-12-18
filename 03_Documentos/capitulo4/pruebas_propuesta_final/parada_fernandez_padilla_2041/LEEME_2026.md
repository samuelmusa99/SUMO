# Traslado de la parada a Fernández Padilla · SUMO 2026

Se compara la propuesta final 2026 con la parada bs_1 en Camino Real frente a la misma propuesta con bs_1 trasladada al ramal lateral de Fernández Padilla. Se reutiliza la geometría esquemática del ensayo de 2041. El control y la variante conservan la bahía bs_0 de Puerto Guaica, el control semafórico y las duraciones programadas de las paradas. Se usa el archivo de demanda privada que carga propuesta_final_2026.sumocfg en la copia ajustada con aforos, SUMO-final-aforo-2026.

Se ejecutan cinco pares de semillas, con 5400 s de simulación y medición por tramos de 900 a 4500 s. Las colas se reportan cada 5 s para la primera semilla. La pérdida de tiempo de red es timeLoss de SUMO y excluye la espera para ingresar al modelo. El tiempo de recorrido del transporte público incluye esa espera y solo compara vehículos identificados que llegaron al destino en ambos escenarios de cada semilla.

Para reproducir la prueba, ejecutar `python ejecutar_2026.py` y `python analizar.py --year 2026` desde esta carpeta. La documentación del modelo esquemático se conserva en LEEME.md.

## Resultado y recomendación

- Tramo El Ejército. El tiempo medio bajó de 13,62 a 10,19 s en las cinco semillas. En la primera semilla, la cola máxima observada bajó de 83,62 m a cero en ese tramo. La bahía registró un máximo de 57,18 m en esa misma semilla.
- Operación de la red. Ambas variantes terminaron con todos los vehículos atendidos y 6635,6 llegadas por corrida en promedio. La pérdida media de tiempo pasó de 84,81 a 84,60 s por vehículo. El tiempo medio en el acceso semaforizado de Costanera subió de 45,49 a 45,86 s.
- Transporte público. Los 100 viajes comparables por semilla pasaron de 271,14 a 301,01 s de recorrido medio, con aumento en las cinco semillas. Entre la salida de 592256719#6 y la salida de ejercito4 el tiempo pasó de 78,84 a 105,58 s. La detención media programada se mantuvo en 22,50 s y Puerto Guaica registró 84 atenciones en cada corrida.
- Comparabilidad. En cada semilla coincidieron los identificadores de todos los vehículos y sus horas de salida programada, reconstruidas a partir de la hora de inserción y su demora, con tolerancia de 0,02 s por el redondeo de SUMO.

Se seleccionó la bahía de Fernández Padilla para la propuesta final de 2026, priorizando el alivio en el tramo El Ejército. La configuración oficial propuesta_final_2026.sumocfg usa los mismos insumos de la variante ensayada. Con la geometría ensayada, el beneficio local en El Ejército vino acompañado de mayor tiempo para el transporte público y un cambio pequeño en la pérdida media de tiempo de red. El trazado de la bahía es esquemático. La incorporación y la cobertura peatonal deben verificarse si se vuelve a estudiar su ubicación.
