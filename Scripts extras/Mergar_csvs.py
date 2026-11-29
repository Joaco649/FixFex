import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import ast
import random
import numpy as np

root = tk.Tk()
root.withdraw()


nombres = 'xyzabcdefghijkmnl'

def leer_csv(nombre_archivo: str, es_datos_tupla: bool = False) -> tuple[list, list]:
    valor_leido = []
    filas_con_error = []
    with open(nombre_archivo, 'r') as archivo_externo:
        for line in archivo_externo:
            try:
                if es_datos_tupla == False:
                    linea_actual = [float(val) for val in line.strip().split(',')]
                    valor_leido.append(linea_actual)
                else:
                    linea_actual = ast.literal_eval(line)
                    valor_leido.append(linea_actual)
            except:
                linea_actual = line.strip().split(',')
                filas_con_error.append(linea_actual)
    return valor_leido, filas_con_error


csv1 = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
csv2 = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])

datos_1, filas_con_error1 = leer_csv(csv1)
datos_2, filas_con_error2 = leer_csv(csv2)

datos_1: np.ndarray = np.array(datos_1)
datos_2: np.ndarray = np.array(datos_2)

datos_final = np.hstack((datos_1, datos_2))

# Busca encabezados
encabezado1: list = None
encabezado2: list = None
for line in filas_con_error1:
    if len(line) >= 1 and line!=['']:
        encabezado1 = line
        break
for line in filas_con_error2:
    if len(line) >= 1 and line!=['']:
        encabezado2 = line
        break

try:
    encabezado_final: list = encabezado1 + encabezado2
except:
    print('Alguno de los csv no tenia encabezado, creando placeholder...')
    encabezado_final = []
    for i in range(datos_final.shape[1]):
        encabezado_final.append(nombres[i])


encabezado_final: str = ','.join(encabezado_final)  


ruta_salida = filedialog.asksaveasfilename(title="Selecciona donde guardar resultados", defaultextension=".csv", filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")], initialfile="resultados.csv")

with open(ruta_salida, 'w') as archivo_salida:
    print(encabezado_final, file=archivo_salida)
    for valor in datos_final:
        print(",".join(str(x) for x in valor), file=archivo_salida)
