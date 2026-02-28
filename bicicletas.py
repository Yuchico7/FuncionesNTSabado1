from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funcionTres import calcular_promedio_notas

#Paso 1 creo el equipo
equipoUno=crear_lista_estudiantes(4)

#Paso 2 Evaluar las componentes de eficiencia, estabilidad y parecido de la bicicleta
notasEficiencia=crear_lista_notas(50)
notasEstabilidad=crear_lista_notas(50)
notasParecido=crear_lista_notas(50)

#Paso 3 Calcular prom notas
eficiencia= calcular_promedio_notas(notasEficiencia)
estabilidad= calcular_promedio_notas(notasEstabilidad)
parecido= calcular_promedio_notas(notasParecido)

#Paso 4 evaluar la bici 
evaluacionFinal= evaluar_bicicleta(eficiencia,estabilidad,parecido)

#Paso 5 mueeestro el resultado
print(f"El resultado del equipo 1 fue: (evaluacionFinal)")
