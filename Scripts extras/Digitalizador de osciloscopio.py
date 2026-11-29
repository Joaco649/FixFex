import tkinter as tk
from tkinter import filedialog
import sys
import sympy as sp
import ast
import numpy as np
import matplotlib.pyplot as plt
from sympy.parsing.latex import parse_latex
from scipy.signal import find_peaks
import os
from pathlib import Path
import pandas as pd
from scipy.stats import linregress
from scipy.ndimage import uniform_filter1d



def suma_cuadratura(a,b):
    return np.sqrt(a**2 + b**2)


root = tk.Tk()
root.withdraw()
archivo_seleccionado = filedialog.askopenfilename(title="Selecciona un archivo", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])

with open(archivo_seleccionado,'r') as archivo:
    contador = 0
    datos = []
    tiempo_anterior = None
    dato_anterior = None
    for line in archivo:
        if contador == 0:
            encabezados = line.strip().split(',')
            if len(encabezados) == 6:
                cantidad_de_canales = 2
            else:
                cantidad_de_canales = 1
            contador += 1
            continue
        try:
            linea = [float(numero) for numero in line.strip().split(',')]
            if contador == 1:
                offset_inicial_tiempo = abs(linea[0])
            if tiempo_anterior is not None and dato_anterior is not None:
                pendiente_CH_1 = (linea[1] - dato_anterior[1])/(linea[0] - dato_anterior[0])
                linea.append(pendiente_CH_1)
                if cantidad_de_canales >= 2:
                    pendiente_CH_2 = (linea[2] - dato_anterior[2])/(linea[0] - dato_anterior[0])
                    linea.append(pendiente_CH_2)
                if contador == 2:
                    datos[0].append(pendiente_CH_1)
                    if cantidad_de_canales >= 2:
                        datos[0].append(pendiente_CH_2)
            dato_anterior = linea
            tiempo_anterior = linea[0]
            contador += 1
            datos.append(linea)
        except:
            continue
    datos = np.array(datos)

# Datos
tiempo = datos[:, 1] + offset_inicial_tiempo
CH_1 = datos[:, 3]
if cantidad_de_canales >= 2:
    CH_2 = datos[:, 5]

# Suavizar para que el ruido no sesgue máximos y mínimos
CH_1_s = uniform_filter1d(CH_1, size=11)
if cantidad_de_canales >= 2:
    CH_2_s = uniform_filter1d(CH_2, size=11)


trigger = 0

inicio_de_la_señal = np.where(datos[:, 3] > trigger)[0][0]
# final_de_la_señal = np.where(datos[:, 3] <= 0.5)[0][0]


offset_tiempo = tiempo[inicio_de_la_señal]
tiempo = tiempo[inicio_de_la_señal:]
tiempo -= offset_tiempo
CH_1 = CH_1[inicio_de_la_señal:]
if cantidad_de_canales >= 2:
    CH_2 = CH_2[inicio_de_la_señal:]



if False:
    # OBTENER PEAKS
    peaks_CH_1, propiedades_peaks_CH_1 = find_peaks(CH_1, prominence=4, distance=20)

    # Obtener los tiempos exactos y los voltajes de esos peaks
    if peaks_CH_1.size != 0:
        tiempos_peaks_CH_1 = tiempo[peaks_CH_1]
        primer_peak_CH1 = peaks_CH_1[0]
        voltajes_peaks_CH1 = CH_1[peaks_CH_1]


    # --- CALCULAR EL PERÍODO ---
    # 1. Calculamos la diferencia de tiempo entre peaks consecutivos
    if peaks_CH_1.size != 0:
        diferencias_T_CH_1 = np.diff(tiempos_peaks_CH_1)
        paso_del_osciloscopio = np.mean(np.diff(tiempo))

    # 2. Sacamos el promedio para tener un valor más robusto (reduce el error experimental)
    if peaks_CH_1.size != 0:
        periodo_promedio_CH_1 = np.mean(diferencias_T_CH_1)
        incertidumbre_periodo_CH_1 = suma_cuadratura(np.std(diferencias_T_CH_1, ddof=1), paso_del_osciloscopio)


    if cantidad_de_canales >= 2:
        peaks_CH_2, propiedades_peaks_CH_2 = find_peaks(CH_2, prominence=1, distance=100)
        if peaks_CH_2.size != 0:
            tiempos_peaks_CH_2 = tiempo[peaks_CH_2]
            primer_peak_CH2 = peaks_CH_2[0]
            voltajes_peaks_CH2 = CH_2[peaks_CH_2]
            diferencias_T_CH_2 = np.diff(tiempos_peaks_CH_2)
            periodo_promedio_CH_2 = np.mean(diferencias_T_CH_2)
            incertidumbre_periodo_CH_2 = suma_cuadratura(np.std(diferencias_T_CH_2, ddof=1), paso_del_osciloscopio)


    if peaks_CH_1.size != 0:
        print(f"Tiempos de los peaks encontrados CH1: {tiempos_peaks_CH_1}")
        print(f"Período promedio estimado CH1: ({periodo_promedio_CH_1} ± {incertidumbre_periodo_CH_1}) s")
    if cantidad_de_canales >= 2:
        if peaks_CH_2.size != 0:
            print(f"Tiempos de los peaks encontrados CH2: {tiempos_peaks_CH_2}")
            print(f"Período promedio estimado CH2: ({periodo_promedio_CH_2} ± {incertidumbre_periodo_CH_2}) s")


print(np.mean(CH_1))

# Grafico
plotear_curvas_suavizadas = False
plotear_peaks = False
plotear_curva_raw = True

plt.figure(figsize=(10, 6))
plt.title('Grafico Voltaje/Tiempo al momento de conmutar')
plt.xlabel('Tiempo [s]')
plt.ylabel('Voltaje [V]')

if plotear_curva_raw == True:
    plt.plot(tiempo, CH_1, color='gold', linestyle='--', linewidth=2, label='CH_1')
    if cantidad_de_canales > 1:
        plt.plot(tiempo, CH_2, color='#0051E0', linestyle='--', linewidth=2, label='CH_2')

if plotear_curvas_suavizadas == True:
    plt.plot(tiempo, CH_1_s, color='green', linestyle='--', linewidth=2, label='Voltaje en la salida rectificada suavizado')
    if cantidad_de_canales > 1:
        plt.plot(tiempo, CH_2_s, color='purple', linestyle='--', linewidth=2, label='Voltaje en la entrada de 12V suavizado')

# --- GRAFICO DE LOS PEAKS ---
if plotear_peaks == True:
    plt.plot(tiempos_peaks_CH_1, voltajes_peaks_CH1, "o", color="#2D2E2F", markersize=8, label='Peaks detectados (CH1)')
    if cantidad_de_canales >= 2:
        plt.plot(tiempos_peaks_CH_2, voltajes_peaks_CH2, "o", color="#1F2021", markersize=8, label='Peaks detectados (CH2)')

plt.grid(True)
plt.legend(
    loc='upper right', 
    fontsize='medium',        # O usa un número directo, ej: fontsize=8
    frameon=True,            # Muestra u oculta el fondo (True/False)
    handlelength=1         # Acorta las líneas de muestra de la leyenda
)
plt.show()