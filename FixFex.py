# ¡¡¡¡IMPORTANTE LEER!!!!! Este programa requiere las librerias lark, antlr4-python3-runtime (VERSION 4.11 O 4.11.1, NO FUNCIONA CON OTRA VERSION) y symengine junto con sympy para funcionar.
# Estas librerias se pueden descargar abriendo el CMD y colocando el siguiente comando: pip install sympy lark antlr4-python3-runtime==4.11 symengine
# Para la variable que quieren calcular el error y el valor, pongan cualquier cosa en sus valores (preferiblemente 0, pero cualquier valor funciona)

# Inicio sesion 29/08 19:15
# Horas extras trabajadas 20-10-2026: 5 horas


# PERSONALIZACION
from rich.console import Console
from rich.theme import Theme
import builtins

# Diccionario de colores
tema_global_colores = Theme({
    "err": "bold bright_red",   # Rojo brillante y en negrita
    "repr.number": "bold bright_yellow",  # Cambia el color de todos los números
    "repr.str": "bright_magenta",       # Cambia el color de los textos entre comillas
})

console = Console(style="light_cyan1", theme=tema_global_colores)
print = console.print

# Redefine input para que cambie de color
def input(str_entrada: str = "") -> str:
    color = "pale_green1"
    return console.input(f"[{color}]{str_entrada}[/{color}]")



import os
import subprocess
# Mensaje de carga! c:
subprocess.run("cls", shell=True)
print("\n ===========================================")
print("            INICIANDO FIXFEX...")
print(" ===========================================")
print("\n  Cargando modulos y librerias...")



import sys
import sympy as sp
from sympy.parsing.latex import parse_latex
import ast
import numpy as np
from matplotlib import pyplot as plt
import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import random
from scipy.optimize import curve_fit
import time



# Clase variable
class Variable():
    def __init__(self, symp, valor_nominal, valor_error):
        self.simbolo_sympy = symp
        self.v_nominal = valor_nominal
        self.v_error = valor_error
        self.der_parcial = None

        # Modo 2: Graficar
        self.es_cte = None
        self.es_independiente = None
        self.es_dependiente = None
        self.es_parametro_a_ajustar = None

    def _cte_establecer_valor_nominal(self):
        if self.es_cte == True:
            try:
                valor_nominal_a_setear = float(input('Ingresa un valor nominal para la cte: '))
            except:
                print('Ingresa un número válido')
            
            self.v_nominal = valor_nominal_a_setear

    def _cte_establecer_valor_error(self):
        if self.es_cte == True:
            try:
                valor_error_a_setear = float(input('Ingresa un valor nominal para la cte: '))
            except:
                print('Ingresa un número válido')
            
            self.v_error = valor_error_a_setear

    def __str__(self):
        return str(self.simbolo_sympy)


# Funciones misclaneas
def GriegoALatex(string: str):
    griego_a_latex = {"alpha": r"\alpha", "beta": r"\beta", "gamma": r"\gamma", "delta": r"\delta", "epsilon": r"\epsilon", "varepsilon": r"\varepsilon", "zeta": r"\zeta", "eta": r"\eta", "theta": r"\theta", "vartheta": r"\vartheta", "iota": r"\iota", "kappa": r"\kappa", "varkappa": r"\varkappa", "lambda": r"\lambda", "mu": r"\mu", "nu": r"\nu", "xi": r"\xi", "omicron": "o", "pi": r"\pi", "varpi": r"\varpi", "rho": r"\rho", "varrho": r"\varrho", "sigma": r"\sigma", "varsigma": r"\varsigma", "tau": r"\tau", "upsilon": r"\upsilon", "phi": r"\phi", "varphi": r"\varphi", "chi": r"\chi", "psi": r"\psi", "omega": r"\omega", "Gamma": r"\Gamma", "Delta": r"\Delta", "Theta": r"\Theta", "Lambda": r"\Lambda", "Xi": r"\Xi", "Pi": r"\Pi", "Sigma": r"\Sigma", "Upsilon": r"\Upsilon", "Phi": r"\Phi", "Psi": r"\Psi", "Omega": r"\Omega"}
    if string in griego_a_latex.keys():
        return griego_a_latex[string]
    else:
        return string
def askYN():
    while True:
        ans = input('Y/N\n')
        if any(ans == letra for letra in 'YySs'):
            return True
        elif any(ans == letra for letra in 'Nn'):
            return False
        print('Ingresa una de las opciones.')
def suma_en_cuadratura(lista_de_numeros: list[float]):
    lista_de_numeros = np.asarray(lista_de_numeros, dtype=float)
    return 1/len(lista_de_numeros) * np.sqrt(np.sum(lista_de_numeros**2))
def desviacion_estadistica(lista_de_numeros: list[float]):
    lista_de_numeros = np.asarray(lista_de_numeros, dtype=float)
    return np.std(lista_de_numeros, ddof=1)/np.sqrt(len(lista_de_numeros))
def para_probar(variables: list[Variable]):
    print('--------------------------------------------------------------')
    print(f'Variables: {variables}')
    for var in variables:
        print('-------------------')
        print(f'Variable: {str(var)}')
        print(f'|   Valor nominal: {var.v_nominal}')
        print(f'|   Error asociado: {var.v_error}')
        print(f'|   Es cte?: {var.es_cter}')
        print(f'|   Es variable independiente?: {var.es_independiente}')
        print(f'|   Es variable dependiente?: {var.es_dependiente}')
    print('--------------------------------------------------------------')


# Funciones archivos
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
def exportar_datos(ruta_salida: str, variables: list[Variable]):
    # Datos de salida
    if ruta_salida == '':
        ruta_salida = Path(__file__).resolve().parent / 'resultados.csv'
        print(f'No seleccionaste ruta. Se utilizó {ruta_salida}')
    try:
        with open(ruta_salida, 'w') as archivo_salida:
            # Encabezado
            encabezado_salida = ''
            for var in variables:
                encabezado_salida += str(var) + ',' + f'err_{str(var)}' + ','
            encabezado_salida = encabezado_salida.rstrip(',')
            builtins.print(encabezado_salida, file=archivo_salida)
            # Valores
            for i in range(len(random.choice(variables).v_nominal)): # Misma cantidad de filas que valores hay (variable random)
                linea_out = ''
                for var in variables:
                    linea_out += str(var.v_nominal[i]) + ',' + str(var.v_error[i]) + ','
                linea_out = linea_out.strip(',')
                builtins.print(linea_out, file=archivo_salida)
        print(f'Se ha guardado tu archivo de salida en {ruta_salida} :)')
    except Exception as error_salida_archivos:
        print(f'No se logró guardar tu archivo. Razón: {error_salida_archivos}')
def pedir_csv() -> str:
    print('Abriendo selector de archivos')
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    ruta = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
    root.destroy()
    return ruta

# Parsing
def parsing(input_usuario: str):
    # Parsing
    constantes_conocidas = {'pi': sp.pi, 'e': sp.E}
    if '\\' in input_usuario:
        # Parsing LATEX
        print('Parsing LATEX')
        try:
            if '=' in input_usuario:
                expr_izq, expr_der = input_usuario.split('=')
                expr_izq = parse_latex(expr_izq, backend="antlr")
                expr_der = parse_latex(expr_der, backend="antlr")
                eq_input = sp.Eq(expr_izq, expr_der)
            else:
                eq_input = parse_latex(input_usuario, backend="antlr")
            sustituciones_constantes = {sp.Symbol(nombre): valor for nombre, valor in constantes_conocidas.items() if sp.Symbol(nombre) in eq_input.free_symbols}
            eq_input = eq_input.subs(sustituciones_constantes)
            # Garantiza variables reales
            símbolos_reales = {s: sp.Symbol(s.name, real=True) for s in eq_input.free_symbols}
            eq_input = eq_input.subs(símbolos_reales)
            return eq_input
        except Exception as e_latex_parse:
            print('Ecuacion invalida')
            print(f'Fallo LATEX por el siguiente error: {e_latex_parse}')
            return e_latex_parse
    else:
        # Parsing normal
        print('Parsing normal')
        try:
            if '=' in input_usuario:
                expr_izq, expr_der = input_usuario.split('=')
                expr_izq = sp.sympify(expr_izq)
                expr_der = sp.sympify(expr_der)
                eq_input = sp.Eq(expr_izq, expr_der)
            else:
                eq_input = sp.sympify(input_usuario)
            sustituciones_constantes = {sp.Symbol(nombre): valor for nombre, valor in constantes_conocidas.items() if sp.Symbol(nombre) in eq_input.free_symbols}
            eq_input = eq_input.subs(sustituciones_constantes)
            # Garantiza variables reales
            símbolos_reales = {s: sp.Symbol(s.name, real=True) for s in eq_input.free_symbols}
            eq_input = eq_input.subs(símbolos_reales)
            return eq_input
        except Exception as e_normal_parse:
            print('Ecuacion invalida')
            print(f'Fallo parsing normal por el siguiente error: {e_normal_parse}')
            return e_normal_parse


# Ingreso de eq
def ingresar_eq():
    # Escritura de eq
    while True:
        input_usuario = input('Ingresa una expresión matemática valida (sin "=" se asume igualada 0): ')
        eq_input = parsing(input_usuario)
        if isinstance(eq_input, Exception):
            print('Ingresa una ecuacion valida.')
            print(f'Error captado: {eq_input}')
            continue
        else:
            variables_en_eq = eq_input.free_symbols
            if not variables_en_eq: # Si no hay variables
                print('Ingresa una ecuacion valida.')
                print('Error captado: No se encontraron variables en la expresión dada.')
                continue
            break

    print('Ecuacion entregada:')
    sp.pprint(eq_input)

    return eq_input
def preguntar_variable_principal(ecuacion_de_entrada: sp.Eq):
    variables_en_eq = ecuacion_de_entrada.free_symbols
    # Variable principal
    while True:
        try:
            var_principal_str = input('Indica la variable a la que quieres calcular el error propagado: ')
            for var in variables_en_eq:
                if str(var) == var_principal_str:
                    var_principal = Variable(var, None, None)
                    break
            ecuacion_despejada_para_la_variable_principal = sp.Eq(var_principal.simbolo_sympy, sp.solve(ecuacion_de_entrada, var_principal.simbolo_sympy).pop().doit())
            break
        except NotImplementedError as error_variable_principal:
            print('La ecuacion dada no tiene solucion analitica!!!!!')
        except Exception as error_variable_principal:
            print('Esa variable no existe. Indica una variable valida')
            print(f'Variables validas: {[str(variable) for variable in variables_en_eq]}')

    print('Ecuacion despejada para la variable principal:')
    sp.pprint(ecuacion_despejada_para_la_variable_principal)
    print(f'Latex para copiar y pegar: {sp.latex(ecuacion_despejada_para_la_variable_principal)}')

    return ecuacion_despejada_para_la_variable_principal, var_principal


# Graficos
def setup_variables(variables: list[Variable]) -> tuple[Variable, Variable]:
    var_independiente = None
    var_dependiente = None
    # Variable principal
    while True:
        try:
            print('Variables para elegir: ', [str(var) for var in variables if  all([var.es_dependiente != True, var.es_independiente != True, var.es_parametro_a_ajustar != True, var.es_cte != True])])
            if var_independiente is None:
                var_seleccionada = input('Indica la variable independiente: ')
                for var in variables:
                    if str(var) == var_seleccionada:
                        var.es_independiente = True
                        var_independiente = var
            else:
                var_seleccionada = input('Indica la variables dependiente: ')
                for var in variables:
                    if str(var) == var_seleccionada:
                        var.es_dependiente = True
                        var_dependiente = var
                        return var_independiente, var_dependiente
        except Exception as error_setup_variables:
            print('Esa variable no existe. Indica una variable valida')
            print(f'Variables validas: {[str(variable) for variable in variables]}')
def seleccionar_ctes(eq_input: sp.Eq, variables: list[Variable]):
    variables_sympy_en_eq = eq_input.free_symbols
    ya_seleccionadas = []
    while True:
        print('Variables disponibles: ', [str(i) for i in variables_sympy_en_eq if str(i) not in ya_seleccionadas])
        print('Escriba "Exit" para salir de la selección de ctes')
        nombre_cte_a_seleccionar = input('Selecciona una variable para setear como cte: ')
        if nombre_cte_a_seleccionar.lower() == 'exit':
            break
        for var in variables_sympy_en_eq:
            if str(var) == nombre_cte_a_seleccionar:
                cte_a_agregar = Variable(var, None, None)
                cte_a_agregar.es_cte = True
                variables.append(cte_a_agregar)
                ya_seleccionadas.append(nombre_cte_a_seleccionar)
def seleccionar_parametros_a_ajustar(eq_input: sp.Eq, variables: list[Variable]):
    variables_sympy_en_eq_strings = {str(var): var for var in eq_input.free_symbols}
    ya_seleccionadas = set()
    while True:
        variables_disponibles = [str(var) for var in variables_sympy_en_eq_strings if str(var) not in ya_seleccionadas]
        print('Variables disponibles: ', variables_disponibles)
        print('Escriba "exit" para salir de la selección de parametros')
        nombre_parametro_a_seleccionar = input('Selecciona una variable para setear como parametro a ajustar: ')
        if nombre_parametro_a_seleccionar.lower() == 'exit':
            break
        if nombre_parametro_a_seleccionar not in variables_disponibles:
            print('Elige una de las opciones.')
            continue
        if nombre_parametro_a_seleccionar in variables_sympy_en_eq_strings:
                parametro_a_agregar = Variable(variables_sympy_en_eq_strings[nombre_parametro_a_seleccionar], None, None)
                parametro_a_agregar.es_parametro_a_ajustar = True
                variables.append(parametro_a_agregar)
                ya_seleccionadas.add(nombre_parametro_a_seleccionar)

def generar_grafico(var_independiente: Variable, var_dependiente: Variable):
    print('¿Quieres una previsualizacion rapida (Y) o modificar cada parametro del grafico? (N)')
    if askYN() == True:
        titulo = f'Grafico entre {str(var_dependiente)} Vs {str(var_independiente)}'
        label_x = str(var_independiente)
        label_y = str(var_dependiente)
        color_grafico = 'green'
    else:
        titulo = input('Ingresa el titulo del grafico: ')
        label_x = input('Ingresa el texto en el eje x: ')
        label_y = input('Ingresa el texto en el eje y: ')
        color_grafico = input('Ingresa el color del grafico: ')

    plt.figure(figsize=(10,6))
    plt.title(titulo)
    plt.xlabel(label_x)
    plt.ylabel(label_y)

    plt.plot(var_independiente.v_nominal, var_dependiente.v_nominal, color=color_grafico, linestyle='--', linewidth=2, label=f'Variable {str(var_dependiente)}')
    plt.legend(loc='best', fontsize='medium', frameon=True, handlelength=1.5 )
    plt.show()



# Ingreso de datos
def _ingresar_dato_manual_simple(var: Variable | sp.Symbol, variables: list[Variable]) -> int:
    """Maneja el ingreso manual de un único valor nominal y su error."""
    tipo_de_entrada = type(var)

    while True:
        try:
            # Recibir valores
            valor_nominal = float(input(f'Ingresa el VALOR asociado a la variable {var}: '))
            error_asociado = float(input(f'Ingresa el ERROR asociado a la variable {var}: '))
            while error_asociado < 0:
                print('Ingresa un error positivo.')
                error_asociado = float(input(f'Ingresa el ERROR asociado a la variable {var}: '))



            if tipo_de_entrada == Variable:
                # Modifica el valor del objeto variable entregado
                var.v_nominal = valor_nominal
                var.v_error = error_asociado
            else :
                # Crea una nueva variable con el simbolo dado y lo agrega a variables
                variables.append(Variable(var, valor_nominal, error_asociado))
            break
        except ValueError as error:
            print('Ingresa un valor valido.')
    return 1
def _ingresar_dato_manual_tupla(var: Variable | sp.Symbol, variables: list[Variable]):
    """Maneja el ingreso manual de múltiples valores en tuplas o listas."""
    cantidad_de_datos_por_variable = None
    tipo_de_entrada = type(var)

    while True:
        valor_nominal = ast.literal_eval(input(f'Ingresa los VALORES asociado a la variable {var} en una tupla/lista (separados por coma): '))
        error_asociado = ast.literal_eval(input(f'Ingresa los ERRORES asociado a la variable {var} en una tupla/lista (separados por coma): '))

        # Checkar si es una lista y si hay misma cantidad de errores que valores nominales
        if not isinstance(valor_nominal, (list, tuple)) or not isinstance(error_asociado, (list, tuple)):
            print('Ingresa una lista o una tupla. (pueden ser valores separados por coma, con o sin parentesis y con o sin corchetes)')
            continue
        if len(valor_nominal) != len(error_asociado):
            print('Cada dato se debe corresponder con un error.')
            continue


        # Checar que todas las variables tengan la misma cantidad de datos
        if cantidad_de_datos_por_variable is None:
            cantidad_de_datos_por_variable = len(valor_nominal)
        else:
            if len(valor_nominal) != cantidad_de_datos_por_variable or len(error_asociado) != cantidad_de_datos_por_variable:
                print('Todas las variables deben tener la misma cantidad de datos.')
                print(f'Cantidad de datos por variable: {cantidad_de_datos_por_variable}')
                continue


        # Tratar de convertir los valores de la lista a numeros
        try:
            valor_nominal = [float(valor) for valor in valor_nominal]
            error_asociado = [float(valor) for valor in error_asociado]
            
            error_valido = True
            for num in error_asociado:
                if num < 0:
                    print('Ingresa errores positivos')
                    error_valido = False
                    break
            if not error_valido:
                continue

            # Convertir a array de numpy
            valor_nominal = np.asarray(valor_nominal)
            error_asociado = np.asarray(error_asociado)

            if tipo_de_entrada == Variable:
                # Modifica el valor del objeto variable entregado
                var.v_nominal = valor_nominal
                var.v_error = error_asociado
            else :
                # Crea una nueva variable con el simbolo dado y lo agrega a variables
                variables.append(Variable(var, valor_nominal, error_asociado))
            break
        except ValueError:
            print('Error: Ingresa valores validos. Solo numeros')
            
    return cantidad_de_datos_por_variable
def _ingresar_datos_desde_archivo(var: Variable | sp.Symbol, variables: list[Variable], datos_archivo: list, es_datos_tupla: bool):
    """Maneja la importación de valores nominales y errores desde un archivo."""
    arch_numero_de_columnas = len(datos_archivo[0])
    tipo_de_entrada: Variable | sp.Symbol = type(var)
    
    while True:
        # Bucle para pedir valor nominal
        while True:
            # Bypass a ingreso manual
            print('[magenta]Escribe "bypass" para establecer un valor de forma manual para la variable actual[/magenta]')
            print(f'¿Qué columna del archivo corresponde al VALOR NOMINAL para {str(var)}?')
            columna_seleccionada_valor_nominal = input(f'Selecciona un número del 0 al {arch_numero_de_columnas-1}: ')
            if columna_seleccionada_valor_nominal == 'bypass':
                cantidad_de_datos_por_variable = _ingresar_dato_manual_simple(var, variables)
                return cantidad_de_datos_por_variable, True
            try:
                columna_seleccionada_valor_nominal = int(columna_seleccionada_valor_nominal)
            except:
                print('Por favor ingresa un número')
                continue
            if columna_seleccionada_valor_nominal > arch_numero_de_columnas-1 or columna_seleccionada_valor_nominal < 0:
                print(f'Ingresa un número de columna válido. Las opciones son: {list(range(arch_numero_de_columnas))}')
                continue
            break

        # Bucle para pedir error
        while True:
            print('¿Quieres usar el mismo error para todos los datos?')
            error_comun = None
            if askYN() == True:
                error_comun = input(f'Ingresa el error comun para la variable {str(var)}: ')
                try:
                    error_comun = float(error_comun)
                except:
                    print('Ingresa un número válido')
                    continue
            else:
                print(f'¿Qué columna del archivo corresponde al ERROR para {str(var)}?')
                columna_seleccionada_error = input(f'Selecciona un número del 0 al {arch_numero_de_columnas-1}: ')
                try:
                    columna_seleccionada_error = int(columna_seleccionada_error)
                except:
                    print('Porfavor ingresa un número')
                    continue
                if columna_seleccionada_error > arch_numero_de_columnas-1 or columna_seleccionada_error < 0:
                    print(f'Ingresa un número de columna válido. Las opciones son: {list(range(arch_numero_de_columnas))}')
                    continue
            break

        valor_nominal = []
        error_asociado = []

        # Obtiene los valores seleccionados
        for line in datos_archivo:
            if es_datos_tupla == False:
                valor_nominal.append(line[columna_seleccionada_valor_nominal])
            else:
                for valor in line[columna_seleccionada_valor_nominal]:
                    valor_nominal.append(valor)
                    
        if error_comun is None:
            for line in datos_archivo:
                if es_datos_tupla == False:
                    error_asociado.append(line[columna_seleccionada_error])
                else:
                    for valor in line[columna_seleccionada_error]:
                        error_asociado.append(valor)
        else:
            error_asociado = [error_comun] * len(valor_nominal)

        print(f'Valores nominales {str(var)}: {valor_nominal} | Valores de error {str(var)}: {error_asociado}')

        if len(valor_nominal) != len(error_asociado):
            print('Error: Cada valor se debe corresponder con un error.')
            print(f'Tamaño valores nominales: {len(valor_nominal)} | Tamaño errores: {len(error_asociado)}')
            continue

        # Convertir a array de numpy
        valor_nominal = np.asarray(valor_nominal)
        error_asociado = np.asarray(error_asociado)

        cantidad_de_datos_por_variable = len(valor_nominal)
        if tipo_de_entrada == Variable:
            # Modifica el valor del objeto variable entregado
            var.v_nominal = valor_nominal
            var.v_error = error_asociado
        else :
            # Crea una nueva variable con el simbolo dado y lo agrega a variables
            variables.append(Variable(var, valor_nominal, error_asociado))
        return cantidad_de_datos_por_variable, False

def ingresar_datos(*, lista_de_entrada: list[Variable] =[], ecuacion_de_entrada: sp.Eq | None = None, var_principal: Variable = Variable(None, None, None), es_datos_de_archivo: bool=False, es_datos_tupla: bool=False, datos_archivo: list | None = None):
    """Función principal que coordina el ingreso de datos según el método seleccionado."""
    cantidad_de_datos_por_variable = 0
    tamaño_estandar = 0

    # Para el bypass
    variables_a_cambiar_tamaño = set()

    # Genera la lista de ctes desde la lista de entrada:
    variables_ctes = [var for var in lista_de_entrada if var.es_cte == True and type(var) == Variable]
    variables_ctes_simbolos_simpy = [var.simbolo_sympy for var in variables_ctes]

    # Genera la lista de parametros a ajustar desde la lista de entrada:
    parametros_a_ajustar = [var for var in lista_de_entrada if var.es_parametro_a_ajustar == True and type(var) == Variable]
    parametros_a_ajustar_simbolos_sympy = [var.simbolo_sympy for var in parametros_a_ajustar]

   
    # Revisa la lista de entrada para crear nuevas variables o modificar sus valores
    for var in lista_de_entrada:
        # Utiliza la entrada de la lista variables
        if var not in variables_ctes and var not in parametros_a_ajustar and var != var_principal:
            if es_datos_de_archivo == False or datos_archivo is None: # A mano
                if es_datos_tupla == False: # Modo normal (un solo valor)
                    cantidad_de_datos_por_variable = _ingresar_dato_manual_simple(var, lista_de_entrada)
                else: # Modo tupla/lista
                    cantidad_de_datos_por_variable = _ingresar_dato_manual_tupla(var, lista_de_entrada)
            else: # Desde archivo
                cantidad_de_datos_por_variable, bypass_check = _ingresar_datos_desde_archivo(var, lista_de_entrada, datos_archivo, es_datos_tupla)
                if bypass_check == True:
                    variables_a_cambiar_tamaño.add(var.simbolo_sympy if type(var) == Variable else var)
            if cantidad_de_datos_por_variable > tamaño_estandar:
                tamaño_estandar = cantidad_de_datos_por_variable

    # Si hay ecuacion, revisa todas sus simbolos para crear nuevas variables
    if ecuacion_de_entrada is not None:
        for var in ecuacion_de_entrada.free_symbols:
            if var != var_principal.simbolo_sympy and var not in variables_ctes_simbolos_simpy and var not in parametros_a_ajustar_simbolos_sympy:
                if es_datos_de_archivo == False or datos_archivo is None: # A mano
                    if es_datos_tupla == False: # Modo normal (un solo valor)
                        cantidad_de_datos_por_variable = _ingresar_dato_manual_simple(var, lista_de_entrada)
                    else: # Modo tupla/lista
                        cantidad_de_datos_por_variable = _ingresar_dato_manual_tupla(var, lista_de_entrada)
                else: # Desde archivo
                    cantidad_de_datos_por_variable, bypass_check = _ingresar_datos_desde_archivo(var, lista_de_entrada, datos_archivo, es_datos_tupla)
                    if bypass_check == True:
                        variables_a_cambiar_tamaño.add(var.simbolo_sympy if type(var) == Variable else var)
            if cantidad_de_datos_por_variable > tamaño_estandar:
                tamaño_estandar = cantidad_de_datos_por_variable


    # Rezise para el bypass
    for var in variables:
        if var.simbolo_sympy in variables_a_cambiar_tamaño:
            var.v_nominal = np.full(tamaño_estandar, var.v_nominal)
            var.v_error = np.full(tamaño_estandar, var.v_error)

    return tamaño_estandar


# Realizar el calculo con eq_entrada: eq de simpy, variable a calcular: str, diccionario de variables: diccionario de la forma variables[str] = [simbolo_simpy, valor_nominal, valor_error, None], entrada_tupla: booleano
def calcular_valor_con_error_propagado(variable_a_calcular: Variable, variables: list[Variable], cantidad_datos_por_variable: int, eq_entrada: sp.Eq, entrada_es_tupla: bool):
    # Setup dependiendo del tipo de dato
    if entrada_es_tupla:
        variable_a_calcular.v_nominal = []
        variable_a_calcular.v_error = []

    # Calculo de derivadas parciales
    for var in variables:
        var.der_parcial = eq_entrada.rhs.diff(var.simbolo_sympy)

    # Calculo valor/es nominal reemplazando en la ecuación
    if not entrada_es_tupla:
        diccionario_de_sustitucion = {var.simbolo_sympy : var.v_nominal for var in variables if var != variable_a_calcular}
        variable_a_calcular.v_nominal = float(eq_entrada.rhs.subs(diccionario_de_sustitucion).evalf())
    else:
        for i in range(cantidad_datos_por_variable):
            diccionario_de_sustitucion = {var.simbolo_sympy : var.v_nominal[i] for var in variables if var != variable_a_calcular}
            variable_a_calcular.v_nominal.append(float(eq_entrada.rhs.subs(diccionario_de_sustitucion).evalf()))

    # Setup dependiendo del modo: calculos intermedios
    if not entrada_es_tupla:
        error_calculado = 0
    else:
        error_calculado = []
        calculos_intermedios_por_variable_para_error = {}
        error_calculado = [0] * cantidad_datos_por_variable
        for var in variables:
            if var != variable_a_calcular:
                calculos_intermedios_por_variable_para_error[var] = []

    # Calculo de errores al cuadrado
    for var in variables:
        if var == variable_a_calcular: # Checar si es la variable principal para no incluirla en el calculo
            continue
        if not entrada_es_tupla:
            error_calculado += (var.v_error * var.der_parcial)**2
        else:
            for i in range(cantidad_datos_por_variable):
                calculos_intermedios_por_variable_para_error[var].append((var.v_error[i] * var.der_parcial)**2)
    if entrada_es_tupla:
        for i in range(cantidad_datos_por_variable):
            for var in variables:
                if var == variable_a_calcular: # Checar si es la variable principal para no incluirla en el calculo
                    continue
                error_calculado[i] += calculos_intermedios_por_variable_para_error[var][i]
    
    # Raiz cuadrada al error para finalizar el calculo
    if not entrada_es_tupla:
        error_calculado = sp.sqrt(error_calculado)
    else:
        error_calculado = [sp.sqrt(valor) for valor in error_calculado]

    # Asignacion de error/es a la variable principal
    if not entrada_es_tupla:
        diccionario_de_sustitucion = {var.simbolo_sympy : var.v_nominal for var in variables if var != variable_a_calcular}
        error_calculado = float(error_calculado.doit().subs(diccionario_de_sustitucion).evalf())
    else:
        for i in range(cantidad_datos_por_variable):
            diccionario_de_sustitucion = {var.simbolo_sympy : var.v_nominal[i] for var in variables if var != variable_a_calcular}
            error_calculado[i] = float(error_calculado[i].subs(diccionario_de_sustitucion).evalf())
    variable_a_calcular.v_error = error_calculado



# Ciclo principal
while True:
    subprocess.run("cls", shell=True)
    print('¿Que desea hacer?; Ingrese el numero correspondiente al modo para elegir')
    print('[1] Propagacion de errores')
    print('[2] Ajuste de curvas')
    print('[3] Generar grafico entre dos variables desde csv')
    print('[4] Generar grafico evaluando ecuacion')
    print('Exit: Ingrese "exit" para salir del programa')
    modo_programa = input('Ans: ')

    if modo_programa == '1':

        # Escritura de ecuacion, obtencion de datos y validacion
        eq_input = ingresar_eq()

        # Selecciona variable principal
        variables = []
        eq_input, variable_principal = preguntar_variable_principal(eq_input)
        variables.append(variable_principal)

        # Ciclo principal
        check_repetir = True
        check_modo_de_entrada_de_datos_tupla = None
        check_modo_de_entrada_de_datos_externa = None
        repeticiones = 0
        log_valores_variable_principal = []
        while check_repetir:
            if repeticiones == 0: # Primera respuesta
                print('¿Quieres trabajar varios valores con la misma ecuación?')
                if askYN() == True:
                    print('¿Los valores se leeran de un archivo (Y) o se escribirán en la consola (N)?')
                    print('*solo hay soporte actualmente para csv con delimitador \",\"')
                    if askYN() == True:
                        check_modo_de_entrada_de_datos_externa = True
                    else:
                        check_modo_de_entrada_de_datos_externa = False
                    print('¿Los valores se entregarán en una tupla/lista (Y) o individualmente? (N)\n*si se usa un archivo, esto significa que cada entrada por fila sería una tupla/lista de valores')
                    if askYN() == True:
                        check_modo_de_entrada_de_datos_tupla = True
                    else:
                        check_modo_de_entrada_de_datos_tupla = False
                else:
                    check_repetir = False
                    check_modo_de_entrada_de_datos_tupla = False
                    check_modo_de_entrada_de_datos_externa = False
            else:
                print('¿Quieres introducir mas valores?')
                if askYN() == False:
                    check_repetir = False
                    break # Finaliza el programa
                variable_principal.v_nominal, variable_principal.v_error, variable_principal.der_parcial = [None] * 3
                variables = [variable_principal]
                
            
            # Se obtienen los datos si se selecciono el modo externo
            if check_modo_de_entrada_de_datos_externa == True:
                archivo_externo_ruta_leer = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
                arch_valores_leidos, arch_filas_con_error = leer_csv(archivo_externo_ruta_leer, check_modo_de_entrada_de_datos_tupla)


            # Pedir datos para las variables
            if check_modo_de_entrada_de_datos_externa:
                cantidad_de_datos_por_variable = ingresar_datos(lista_de_entrada=variables ,var_principal=variable_principal, ecuacion_de_entrada=eq_input, es_datos_de_archivo=check_modo_de_entrada_de_datos_externa, es_datos_tupla=check_modo_de_entrada_de_datos_tupla, datos_archivo=arch_valores_leidos)
            else:
                cantidad_de_datos_por_variable = ingresar_datos(lista_de_entrada=variables, var_principal=variable_principal, ecuacion_de_entrada=eq_input, es_datos_de_archivo=check_modo_de_entrada_de_datos_externa, es_datos_tupla=check_modo_de_entrada_de_datos_tupla)


            # Realizar los calculos
            calcular_valor_con_error_propagado(variable_principal, variables, cantidad_de_datos_por_variable, eq_input, any([check_modo_de_entrada_de_datos_externa, check_modo_de_entrada_de_datos_tupla]))

            
            valores_nominales_totales_obtenidos = []
            errores_totales_obtenidos = []
            # Presentacion de resultados
            print('\n==========================================================================')
            print(f'Se han obtenido los siguientes valores para {str(variable_principal)}:')
            if not any([check_modo_de_entrada_de_datos_tupla, check_modo_de_entrada_de_datos_externa]):
                print(f'Resultado final: {str(variable_principal)} = {variable_principal.v_nominal} ± {variable_principal.v_error}')
                print(f'Latex para copiar y pegar: {GriegoALatex(str(variable_principal))} = {variable_principal.v_nominal} \\pm {variable_principal.v_error}')
                log_valores_variable_principal.append([variable_principal.v_nominal, variable_principal.v_error])
            else:
                for i in range(cantidad_de_datos_por_variable):
                    print(f'Iteracion {i+1}: {str(variable_principal)} = {variable_principal.v_nominal[i]} ± {variable_principal.v_error[i]}')
                print(f'\nValor nominal promedio y suma por cuadratura de errores para {str(variable_principal)}: {np.mean(np.array(variable_principal.v_nominal))} ± {np.sqrt(suma_en_cuadratura(np.array(variable_principal.v_error))**2 + desviacion_estadistica(np.array(variable_principal.v_nominal))**2)}')
            print('\n==========================================================================')
              
            repeticiones += 1
        
        # Salida del bucle principal
        if repeticiones > 1 and not any([check_modo_de_entrada_de_datos_externa, check_modo_de_entrada_de_datos_tupla]):
            print('Resumen de la sesion:')
            for (i, valores) in enumerate(log_valores_variable_principal):
                print(f'Iteracion {i+1}: {str(variable_principal)} = {valores[0]} ± {valores[1]}')
                valores_nominales_totales_obtenidos.append(valores[0])
                errores_totales_obtenidos.append(valores[1])
            valores_nominales_totales_obtenidos, errores_totales_obtenidos = np.array(valores_nominales_totales_obtenidos), np.array(errores_totales_obtenidos)
            print(f'Valor nominal promedio y suma por cuadratura de errores para {str(variable_principal)}: {np.mean(valores_nominales_totales_obtenidos)} ± {np.sqrt(suma_en_cuadratura(errores_totales_obtenidos)**2 + desviacion_estadistica(valores_nominales_totales_obtenidos)**2)}')

        # Exportar datos
        print('¿Quieres exportar los datos de salida a un csv?')
        if askYN() == True:
            ruta_salida = filedialog.asksaveasfilename(title="Selecciona donde guardar resultados", defaultextension=".csv", filetypes=[("Archivos CSV", "*.csv"), ("Todos los archivos", "*.*")], initialfile="resultados.csv")
            exportar_datos(ruta_salida, variables)

        print('Volver al menu?')
        if askYN() == False:
            subprocess.run("cls", shell=True)
            raise SystemExit(1)

    elif modo_programa == '2':
        # Ingresar eq a la que comparar
        eq_input = ingresar_eq()


        # Seleccionar parametros a ajustar
        variables: list[Variable] = []
        seleccionar_parametros_a_ajustar(eq_input, variables)


        # Ingresar valores
        archivo_externo_ruta_leer = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
        arch_valores_leidos, _ =  leer_csv(archivo_externo_ruta_leer)
        cantidad_de_datos_por_variable = ingresar_datos(lista_de_entrada=variables, ecuacion_de_entrada=eq_input, es_datos_de_archivo=True, datos_archivo=arch_valores_leidos)


        # Setea las variables independiente y dependiente
        var_independiente, var_dependiente = setup_variables(variables)

        # Despeja para la variable dependiente
        eq_input: sp.Eq = sp.Eq(var_dependiente.simbolo_sympy, sp.solve(eq_input, var_dependiente.simbolo_sympy).pop().doit())

        # print('Variables: ', [str(i) for i in variables])
        # print('Estados: ', [(i.es_independiente, i.es_dependiente, i.es_cte) for i in variables])

        # Crea una lista con todas las variables q no son la independiente ni dependiente
        parametros_a_ajustar: list[Variable] = [var for var in variables if var.es_parametro_a_ajustar == True]
        parametros_a_ajustar_simbolos_sympy: list[sp.Symbol] = [var.simbolo_sympy for var in variables if var != var_independiente and var != var_dependiente]

        # Crear una funcion desde la ecuacion para usar curve_fit y evaluar
        ecuacion_ajuste = sp.lambdify([var_independiente.simbolo_sympy] + parametros_a_ajustar_simbolos_sympy, eq_input.rhs, modules='numpy')
        
        # Pide una semilla
        semilla = None
        print(f'Parametros a ajustar: {[str(var) for var in parametros_a_ajustar]}')
        print('¿Quieres ingresar valores iniciales para empezar a buscar en los parametros? (por defecto [1] para cada parametro, deben ir en orden)')
        if askYN() == True:
            while semilla is None:
                try:
                    semilla = input('Ingresa un valor para las ctes iniciales: ')
                    semilla = ast.literal_eval(semilla)
                    if isinstance(semilla, (list, tuple)) == False:
                        print('Ingresa una lista de valores validos')
                        semilla = None
                        continue
                    semilla = [float(valor) for valor in semilla]
                except:
                    print('Ingresa numeros dentro de la semila')
                    semilla = None
                

        # Realiza el juste con curve_fit
        valores_optimos, matriz_de_covarianza = curve_fit(ecuacion_ajuste, np.array(var_independiente.v_nominal), np.array(var_dependiente.v_nominal), p0=semilla, sigma=var_dependiente.v_error if np.all(var_dependiente.v_error > 0) else None, absolute_sigma=False, bounds=(-np.inf, np.inf), method=None)
        errores = np.sqrt(np.diag(matriz_de_covarianza))


        # Asignar los valores calculados a los parametros
        for index in range(len(valores_optimos)):
            parametros_a_ajustar[index].v_nominal = valores_optimos[index]
            parametros_a_ajustar[index].v_error = errores[index]

        # Ver resultados
        print('--------------------------------------------------------------')
        print(f'Parametros a ajustar: {[str(var) for var in parametros_a_ajustar]}')
        for var in parametros_a_ajustar:
            print(f'Parametro: {str(var)}')
            print(f'|   Valor nominal: {var.v_nominal}')
            print(f'|   Error asociado: {var.v_error}')
        print('--------------------------------------------------------------')

        input('Ingresa cualquier tecla para continuar...')

        # plt.figure(figsize=(10,6))
        # plt.plot(var_independiente.v_nominal, var_dependiente.v_nominal, color='green', linestyle='--', linewidth=2, label='Leyenda')
        # plt.show()

    elif modo_programa == '3':
        print('[magenta] Esta opcion esta en desarrollo todavía, es una versión simplificada... [/magenta]')
        variables = [Variable(sp.Symbol('x'), None, None), Variable(sp.Symbol('y'), None, None)]

        # Ingresar valores
        archivo_externo_ruta_leer = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
        arch_valores_leidos, _ =  leer_csv(archivo_externo_ruta_leer)
        arch_valores_leidos = np.asarray(arch_valores_leidos)


        # Ingresar datos
        cantidad_de_datos_por_variable = ingresar_datos(lista_de_entrada=variables, es_datos_de_archivo=True, datos_archivo=arch_valores_leidos)


        # Determinar variables dependiente e independiente
        var_independiente, var_dependiente = setup_variables(variables)

        generar_grafico(var_independiente, var_dependiente)

    elif modo_programa == '4':
        if False:
            variables: list[Variable] = []

            # Ingresar eq a la que comparar
            eq_input = ingresar_eq()

            # Ingresar valores
            archivo_externo_ruta_leer = pedir_csv()
            arch_valores_leidos, _ =  leer_csv(archivo_externo_ruta_leer)
            arch_valores_leidos = np.asarray(arch_valores_leidos)


            # Ingresar datos
            cantidad_de_datos_por_variable = ingresar_datos(lista_de_entrada=variables, ecuacion_de_entrada=eq_input, es_datos_de_archivo=True, datos_archivo=arch_valores_leidos)


            # Determinar variables dependiente e independiente
            var_independiente, var_dependiente = setup_variables(variables)


            # Despeja para la variable dependiente
            eq_input: sp.Eq = sp.Eq(var_dependiente.simbolo_sympy, sp.solve(eq_input, var_dependiente.simbolo_sympy).pop().doit())

            # Crear una funcion desde la ecuacion para usar curve_fit y evaluar
            funcion_a_evaluar = sp.lambdify([var_independiente.simbolo_sympy] + var_dependiente, eq_input.rhs, modules='numpy')
            generar_grafico(var_independiente, var_dependiente)
        print('No implementado todavia c:')
        time.sleep(1)

    
    elif modo_programa.lower() == 'exit':
        subprocess.run("cls", shell=True)
        raise SystemExit(0)
    else:
        print('[err]Elija una opcion de las disponibles[/err]\n')
        time.sleep(1)
        
