# Traslado de la parada de Camino Real a Fernández Padilla · SUMO 2041

El control conserva la parada bs_1 en el tramo El Ejército después de Camino Real. La variante traslada bs_1 a un ramal lateral esquemático en el sector Fernández Padilla, conectando el tramo de llegada desde Lechería con la curva hacia Camino Real. Se mantienen la parada bs_0 de Puerto Guaica en sentido contrario, el programa semafórico del control y los orígenes y destinos del transporte público. La zona de detención mide 20 m dentro del ramal modelado. Las detenciones de autobuses y carritos duran 30 s y 15 s, respectivamente, en ambos casos.

Ambos escenarios usan la demanda ajustada de 2041 del escenario sin avenida a Colinas. El análisis verifica que los archivos de demanda privada sean idénticos entre escenarios para cada semilla. Se simulan 5400 s, con medición por tramos de 900 a 4500 s. Se desactiva el teletransporte por atasco. La pérdida de tiempo de red es el indicador timeLoss de SUMO y excluye la demora de inserción. Los tiempos de transporte público incluyen la demora de inserción, se calculan para los mismos vehículos con llegada registrada en ambos escenarios y se promedian por semilla. Las llegadas y los vehículos pendientes de entrada corresponden al cierre de toda la corrida.

Las colas se muestrean cada 5 s en una repetición de la primera semilla, en la misma ventana de medición por tramos. Se usa la mayor longitud entre los carriles del tramo en cada instante. Este indicador corresponde al tramo reportado por SUMO y su máximo no mide la extensión de una cola a través de varios tramos.

## Repetición

Ejecutar con Python y con SUMO y NETCONVERT en PATH. Las entradas son la red ajustada de propuesta final y las demandas de la prueba 2041 sin avenida a Colinas, identificadas en ejecutar.py.

```powershell
python ejecutar.py
python ejecutar.py --colas
python analizar.py
python -c 'from analizar import queue_comparison; queue_comparison()'
```

La bahía es una representación operativa para comparar escenarios. Su posición y dimensiones requieren verificación de campo, considerando los giros de la isla, el acceso peatonal, la visibilidad y el espacio para la reincorporación.

## Resultado

Con cinco semillas, el tiempo de recorrido del tramo El Ejército bajó de 12,53 a 10,10 s y disminuyó en las cinco. El tiempo en el acceso semaforizado de la Costanera subió de 46,44 a 47,63 s. La pérdida media de tiempo de red fue de 367,56 y 367,93 s, respectivamente. Las llegadas medias pasaron de 8432,8 a 8483,4, con aumento en tres semillas y descenso en dos. En el recorrido de transporte público afectado, el tiempo medio de los viajes emparejados pasó de 788,48 a 755,53 s y bajó en cuatro semillas. Las atenciones de la parada de Puerto Guaica se mantuvieron en 78,2 por corrida en promedio.

En la primera semilla, la cola del tramo El Ejército pasó de un promedio de 1,67 m y un máximo de 84,04 m a cero durante la ventana observada. La cola media en el acceso semaforizado de la Costanera fue de 33,80 y 34,00 m, respectivamente. El ramal nuevo alcanzó una cola máxima de 44,17 m en esta misma semilla.

El traslado puede incorporarse en la tesis como alternativa de mejora puntual del transporte público. Para decidir si sustituye a la parada de Camino Real se requiere verificar la cobertura peatonal de ambas ubicaciones, además de la geometría en campo. La prueba muestra un alivio local en El Ejército y resultados mixtos para la red.
