# ¡¡¡¡IMPORTANTE LEER!!!!! Este programa requiere las librerias lark, antlr4-python3-runtime (VERSION 4.11 O 4.11.1, NO FUNCIONA CON OTRA VERSION) y symengine junto con sympy para funcionar.
# Estas librerias se pueden descargar abriendo el CMD y colocando el siguiente comando: pip install sympy lark antlr4-python3-runtime==4.11 symengine
# Para la variable que quieren calcular el error y el valor, pongan cualquier cosa en sus valores (preferiblemente 0, pero cualquier valor funciona)

# Inicio sesion 29/08 19:15
# Horas extras trabajadas 20-10-2026: 5 horas

import sys
import sympy as sp
from sympy.parsing.latex import parse_latex
import ast
import numpy as np
import matplotlib as plot
import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import random

# Funciones misclaneas
def GriegoALatex(string):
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
def suma_en_cuadratura(lista_de_numeros):
    lista_de_numeros = np.asarray(lista_de_numeros, dtype=float)
    return 1/len(lista_de_numeros) * np.sqrt(np.sum(lista_de_numeros**2))
def desviacion_estadistica(lista_de_numeros):
    lista_de_numeros = np.asarray(lista_de_numeros, dtype=float)
    return np.std(lista_de_numeros, ddof=1)/np.sqrt(len(lista_de_numeros))
def leer_csv(nombre_archivo, es_datos_tupla):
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


def parsing(input_usuario):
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
            return eq_input
        except Exception as e_normal_parse:
            print('Ecuacion invalida')
            return e_normal_parse

# Ingreso de eq
def ingresar_eq():
    # Escritura de eq
    while True:
        input_usuario = input('Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): ')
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

    variables = {}
    # Variable principal
    while True:
        try:
            variable_principal = input('Indica la variable a la que quieres calcular el error propagado: ')
            for var in variables_en_eq:
                if str(var) == variable_principal:
                    variables[variable_principal] = [var, None, None, None]
                    break
            eq_input = sp.Eq(variables[variable_principal][0], sp.solve(eq_input, variables[variable_principal][0]).pop().doit())
            break
        except KeyError as error_variable_principal:
            print('Esa variable no existe. Indica una variable valida')
            print(f'Variables validas: {[str(variable) for variable in variables_en_eq]}')
        except NotImplementedError as error_variable_principal:
                sys.tracebacklimit = 0
                raise NotImplementedError('La ecuacion dada no tiene solucion analitica!!!!!')


    print('Ecuacion despejada para la variable principal:')
    sp.pprint(eq_input)
    print(f'Latex para copiar y pegar: {sp.latex(eq_input)}')

    return eq_input, variables, variable_principal

# Ingreso de datos
def _ingresar_dato_manual_simple(var, variables):
    """Maneja el ingreso manual de un único valor nominal y su error."""
    while True:
        try:
            valor_nominal = float(input(f'Ingresa el VALOR asociado a la variable {var}: '))
            error_asociado = float(input(f'Ingresa el ERROR asociado a la variable {var}: '))
            while error_asociado < 0:
                print('Ingresa un error positivo.')
                error_asociado = float(input(f'Ingresa el ERROR asociado a la variable {var}: '))
            variables[str(var)] = [var, valor_nominal, error_asociado, None]
            break
        except ValueError as error:
            print('Ingresa un valor valido.')
    return 1
def _ingresar_dato_manual_tupla(var, variables, cantidad_de_datos_por_variable):
    """Maneja el ingreso manual de múltiples valores en tuplas o listas."""
    while True:
        valor_nominal = ast.literal_eval(input(f'Ingresa los VALORES asociado a la variable {var} en una tupla/lista (separados por coma): '))
        error_asociado = ast.literal_eval(input(f'Ingresa los ERRORES asociado a la variable {var} en una tupla/lista (separados por coma): '))
        
        if not isinstance(valor_nominal, (list, tuple)) or not isinstance(error_asociado, (list, tuple)):
            print('Ingresa una lista o una tupla. (pueden ser valores separados por coma, con o sin parentesis y con o sin corchetes)')
            continue
        if len(valor_nominal) != len(error_asociado):
            print('Cada dato se debe corresponder con un error.')
            continue
            
        if cantidad_de_datos_por_variable is None:
            cantidad_de_datos_por_variable = len(valor_nominal)
        else:
            if len(valor_nominal) != cantidad_de_datos_por_variable or len(error_asociado) != cantidad_de_datos_por_variable:
                print('Todas las variables deben tener la misma cantidad de datos.')
                print(f'Cantidad de datos por variable: {cantidad_de_datos_por_variable}')
                continue
                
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
                
            variables[str(var)] = [var, valor_nominal, error_asociado, None]
            break
        except ValueError:
            print('Ingresa un valor valido')
            
    return cantidad_de_datos_por_variable
def _ingresar_datos_desde_archivo(var, variables, datos_archivo, es_datos_tupla):
    """Maneja la importación de valores nominales y errores desde un archivo."""
    arch_numero_de_columnas = len(datos_archivo[0])
    
    while True:
        # Bucle para pedir valor nominal
        while True:
            print(f'¿Qué columna del archivo corresponde al VALOR NOMINAL para {str(var)}?')
            columna_seleccionada_valor_nominal = input(f'Selecciona un número del 0 al {arch_numero_de_columnas-1}: ')
            try:
                columna_seleccionada_valor_nominal = int(columna_seleccionada_valor_nominal)
            except:
                print('Porfavor ingresa un número')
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

        if len(valor_nominal) != len(error_asociado):
            print('Cada valor se debe corresponder con un error')
            continue
            
        cantidad_de_datos_por_variable = len(valor_nominal)
        variables[str(var)] = [var, valor_nominal, error_asociado, None]
        return cantidad_de_datos_por_variable
def ingresar_datos(eq_input, variables, es_datos_de_archivo, es_datos_tupla, datos_archivo=None):
    """Función principal que coordina el ingreso de datos según el método seleccionado."""
    cantidad_de_datos_por_variable = None
    variables_en_eq = eq_input.free_symbols
    
    for var in variables_en_eq:
        if var != variables[variable_principal][0]:
            if es_datos_de_archivo == False: # A mano
                if es_datos_tupla == False: # Modo normal (un solo valor)
                    cantidad_de_datos_por_variable = _ingresar_dato_manual_simple(var, variables)
                else: # Modo tupla/lista
                    cantidad_de_datos_por_variable = _ingresar_dato_manual_tupla(var, variables, cantidad_de_datos_por_variable)
            else: # Desde archivo
                cantidad_de_datos_por_variable = _ingresar_datos_desde_archivo(var, variables, datos_archivo, es_datos_tupla)
                
    return cantidad_de_datos_por_variable

# Realizar el calculo con eq_entrada: eq de simpy, variable a calcular: str, diccionario de variables: diccionario de la forma variables[str] = [simbolo_simpy, valor_nominal, valor_error, None], entrada_tupla: booleano
def calcular_valor_con_error_propagado(variable_a_calcular, eq_entrada, diccionario_variables, entrada_tupla):
    # Asignacion valores mudos para la variable principal dependiendo del modo
    if entrada_tupla == False: # Modo normal
        variables[variable_principal] = [variables[variable_principal][0], 0, 0, None]
        cantidad_datos_por_variable = 1
    else: # Modo tupla y modo externo
        variables[variable_principal] = [variables[variable_principal][0], [], [], None]
        cantidad_datos_por_variable = max([len(a[1]) for a in random.sample(list(diccionario_variables.values()), k=2)])

    # variables es un diccionario de la forma variables[str] = [simbolo_simpy, valor_nominal, valor_error, None]

    # Calculo de derivadas parciales
    for var in diccionario_variables:
        derivada_parcial_asociada = eq_entrada.rhs.diff(diccionario_variables[var][0])
        diccionario_variables[var][3] = derivada_parcial_asociada

    # Calculo valor/es nominal reemplazando en la ecuación
    if not entrada_tupla:
        diccionario_de_sustitucion = {dato[0] : dato[1] for dato in diccionario_variables.values() if dato[0] != diccionario_variables[variable_a_calcular][0]}
        diccionario_variables[variable_a_calcular][1] = float(eq_entrada.rhs.subs(diccionario_de_sustitucion).evalf())
    else:
        for i in range(cantidad_datos_por_variable):
            diccionario_de_sustitucion = {dato[0] : dato[1][i] for dato in diccionario_variables.values() if dato[0] != diccionario_variables[variable_a_calcular][0]}
            diccionario_variables[variable_a_calcular][1].append(float(eq_entrada.rhs.subs(diccionario_de_sustitucion).evalf()))

    # Setup dependiendo del modo
    if not entrada_tupla:
        error_calculado = 0
    else:
        error_calculado = []
        calculos_intermedios_por_variable_para_error = {}
        error_calculado = [0] * cantidad_datos_por_variable
        for var in diccionario_variables:
            if var != variable_a_calcular:
                calculos_intermedios_por_variable_para_error[var] = []

    # Calculo de errores al cuadrado
    for var in diccionario_variables:
        if diccionario_variables[var][0] == diccionario_variables[variable_a_calcular][0]: # Checar si es la variable principal para no incluirla en el calculo
            continue
        if not entrada_tupla:
            error_calculado += (diccionario_variables[var][2] * diccionario_variables[var][3])**2
        else:
            for i in range(cantidad_datos_por_variable):
                calculos_intermedios_por_variable_para_error[var].append((diccionario_variables[var][2][i] * diccionario_variables[var][3])**2)
    if entrada_tupla:
        for i in range(cantidad_datos_por_variable):
            for var in diccionario_variables:
                if diccionario_variables[var][0] == diccionario_variables[variable_a_calcular][0]: # Checar si es la variable principal para no incluirla en el calculo
                    continue
                error_calculado[i] += calculos_intermedios_por_variable_para_error[var][i]
    
    # Raiz cuadrada al error para finalizar el calculo
    if not entrada_tupla:
        error_calculado = sp.sqrt(error_calculado)
    else:
        error_calculado = [sp.sqrt(valor) for valor in error_calculado]

    # Asignacion de error/es a la variable principal
    if not entrada_tupla:
        error_calculado = float(error_calculado.subs(diccionario_de_sustitucion).evalf())
    else:
        for i in range(cantidad_datos_por_variable):
            diccionario_de_sustitucion = {dato[0] : dato[1][i] for dato in diccionario_variables.values() if dato[0] != diccionario_variables[variable_a_calcular][0]}
            error_calculado[i] = float(error_calculado[i].subs(diccionario_de_sustitucion).evalf())
    diccionario_variables[variable_a_calcular][2] = error_calculado

    # variables sale como un diccionario de la forma variables[str] = [simbolo_simpy, valor_nominal, valor_error, eq_derivada_parcial]


while True:
    print('Que desea hacer?; Ingrese el numero correspondiente al modo para elegir')
    print('1. Propagacion de errores')
    print('2. Graficacion de datos')
    print('Exit: Ingrese Exit para salir')
    modo_programa = input('Ans: ')
    if modo_programa == '1':

        # Escritura de ecuacion, obtencion de datos y validacion
        eq_input, variables, variable_principal = ingresar_eq()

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


            # Se obtienen los datos si se selecciono el modo externo
            if check_modo_de_entrada_de_datos_externa == True:
                archivo_externo_ruta_leer = filedialog.askopenfilename(title="Selecciona un archivo para leer los datos", filetypes=[("Archivos CSV", "*.csv"), ("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")])
                arch_valores_leidos, arch_filas_con_error = leer_csv(archivo_externo_ruta_leer, check_modo_de_entrada_de_datos_tupla)



            # Pedir datos para las variables
            if check_modo_de_entrada_de_datos_externa:
                cantidad_de_datos_por_variable = ingresar_datos(eq_input, variables, check_modo_de_entrada_de_datos_externa, check_modo_de_entrada_de_datos_tupla, arch_valores_leidos)
            else:
                cantidad_de_datos_por_variable = ingresar_datos(eq_input, variables, check_modo_de_entrada_de_datos_externa, check_modo_de_entrada_de_datos_tupla)


            # Realizar los calculos
            calcular_valor_con_error_propagado(variable_principal, eq_input, variables, any([check_modo_de_entrada_de_datos_externa, check_modo_de_entrada_de_datos_tupla]))

            
            valores_nominales_totales_obtenidos = []
            errores_totales_obtenidos = []
            # Presentacion de resultados
            print(f'Se han obtenido los siguientes valores para {variable_principal}:')
            if not any([check_modo_de_entrada_de_datos_tupla, check_modo_de_entrada_de_datos_externa]):
                print(f'Valor principal: {variables[variable_principal][1]}; Error calculado: {variables[variable_principal][2]}')
                print(f'Resultado final: {variable_principal} = {variables[variable_principal][1]} ± {variables[variable_principal][2]}')
                print(f'Latex para copiar y pegar: {GriegoALatex(variable_principal)} = {variables[variable_principal][1]} \\pm {variables[variable_principal][2]}')
                log_valores_variable_principal.append(variables[variable_principal][1:3])
            else:
                for i in range(cantidad_de_datos_por_variable):
                    print(f'Iteracion {i+1}: {variable_principal} = {variables[variable_principal][1][i]} ± {variables[variable_principal][2][i]}')
                print(f'Valor nominal promedio y suma por cuadratura de errores para {variable_principal}: {np.mean(np.array(variables[variable_principal][1]))} ± {np.sqrt(suma_en_cuadratura(np.array(variables[variable_principal][2]))**2 + desviacion_estadistica(np.array(variables[variable_principal][1]))**2)}')

            print('¿Quieres exportar los datos de salida a un csv?')
            if askYN() == True:
                # Datos de salida
                nombre_salida = input('Ingresa el nombre que tendrá el archivo de salida (sin la extensión): ')
                nombre_salida += '.csv'
                carpeta_script = Path(__file__).resolve().parent
                ruta_salida = carpeta_script / nombre_salida
                with open(ruta_salida, 'w') as archivo_salida:
                    # Encabezado
                    encabezado_salida = ''
                    for var in variables:
                        encabezado_salida += str(variables[var][0]) + ',' + f'err_{str(variables[var][0])}' + ','
                    encabezado_salida = encabezado_salida.rstrip(',')
                    print(encabezado_salida, file=archivo_salida)
                    # Valores
                    for i in range(len(variables[variable_principal][1])): # Misma cantidad de filas que valores hay (misma cantidad de valores para todas, se elige la variable principal pq si)
                        linea_out = ''
                        for var in variables:
                            linea_out += str(variables[var][1][i]) + ',' + str(variables[var][2][i]) + ','
                        linea_out = linea_out.strip(',')
                        print(linea_out, file=archivo_salida)
                print(f'Se ha guardado tu archivo de salida en {ruta_salida} :)')
                  
            repeticiones += 1
        
        # Salida del bucle principal
        if repeticiones > 1 and check_modo_de_entrada_de_datos_tupla == False and check_modo_de_entrada_de_datos_externa == False:
            print('Resumen de la sesion:')
            for (i, valores) in enumerate(log_valores_variable_principal):
                print(f'Iteracion {i+1}: {variable_principal} = {valores[0]} ± {valores[1]}')
                valores_nominales_totales_obtenidos.append(valores[0])
                errores_totales_obtenidos.append(valores[1])
            valores_nominales_totales_obtenidos, errores_totales_obtenidos = np.array(valores_nominales_totales_obtenidos), np.array(errores_totales_obtenidos)
            print(f'Valor nominal promedio y suma por cuadratura de errores para {variable_principal}: {np.mean(valores_nominales_totales_obtenidos)} ± {np.sqrt(suma_en_cuadratura(errores_totales_obtenidos)**2 + desviacion_estadistica(valores_nominales_totales_obtenidos)**2)}')
        print('Volver al menu?')
        if askYN() == False:
            raise SystemExit(1)
    elif modo_programa == '2':
        pass
    elif modo_programa == 'Exit':
        break
    else:
        print('Elija una opcion correcta')