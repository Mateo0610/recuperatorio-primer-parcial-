centros_medicos = ["Buenos Aires", "San Juan", "Jujuy", "Neuquen"]
insumos_medicos = ["Guantes descartables", "Mascarilla quirurgica", "jeringas", "alcohol en gel", "test rapidos"]

from funciones import *
for i in range (len(matriz_nueva)):
  print(matriz_nueva[i])

for i in range (len(insumos_medicos)):
     print(buscar_maximo_en_cat(matriz_nueva, i))

