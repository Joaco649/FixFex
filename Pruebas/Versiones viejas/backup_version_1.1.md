# ¡¡¡¡IMPORTANTE LEER!!!!! Este programa requiere las librerias lark, antlr4-python3-runtime (VERSION 4.11 O 4.11.1, NO FUNCIONA CON OTRA VERSION) y symengine junto con sympy para funcionar.
# Estas librerias se pueden descargar abriendo el CMD y colocando el siguiente comando: pip install sympy lark antlr4-python3-runtime==4.11 symengine
# Para la variable que quieren calcular el error y el valor, pongan cualquier cosa en sus valores (preferiblemente 0, pero cualquier valor funciona)

# Inicio sesion 29/08 19:15

import sys
import sympy as sp
import ast
import numpy as np
import matplotlib as plot
from sympy.parsing.latex import parse_latex
def GriegoALatex(string):
    griego_a_latex = {"alpha": r"\alpha", "beta": r"\beta", "gamma": r"\gamma", "delta": r"\delta", "epsilon": r"\epsilon", "varepsilon": r"\varepsilon", "zeta": r"\zeta", "eta": r"\eta", "theta": r"\theta", "vartheta": r"\vartheta", "iota": r"\iota", "kappa": r"\kappa", "varkappa": r"\varkappa", "lambda": r"\lambda", "mu": r"\mu", "nu": r"\nu", "xi": r"\xi", "omicron": "o", "pi": r"\pi", "varpi": r"\varpi", "rho": r"\rho", "varrho": r"\varrho", "sigma": r"\sigma", "varsigma": r"\varsigma", "tau": r"\tau", "upsilon": r"\upsilon", "phi": r"\phi", "varphi": r"\varphi", "chi": r"\chi", "psi": r"\psi", "omega": r"\omega", "Gamma": r"\Gamma", "Delta": r"\Delta", "Theta": r"\Theta", "Lambda": r"\Lambda", "Xi": r"\Xi", "Pi": r"\Pi", "Sigma": r"\Sigma", "Upsilon": r"\Upsilon", "Phi": r"\Phi", "Psi": r"\Psi", "Omega": r"\Omega"}
    if string in griego_a_latex.keys():
        return griego_a_latex[string]
    else:
        return string
def suma_en_cuadratura(lista_de_numeros):
    lista_de_numeros = np.asarray(lista_de_numeros, dtype=float)
    return 1/len(lista_de_numeros) * np.sqrt(np.sum(lista_de_numeros**2))
def desviacion_estadistica(lista_de_numeros):
    lista_de_numeros = np.asarray(lista_de_numeros, dtype=float)
    return np.std(lista_de_numeros, ddof=1)/np.sqrt(len(lista_de_numeros))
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

modo_programa = input('Que desea hacer?; Ingrese el numero correspondiente al modo para elegir')
print('1. Propagacion de errores')
print('2. Graficacion de datos')
print('Exit: Ingrese Exit para salir')
while True:
    if modo_programa == '1':
        # Escritura de ecuacion y validacion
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
                        variables[variable_principal] = [var, None, None]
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


        # Ciclo principal
        check_repetir = True
        check_repetir_respuesta = None
        check_modo_de_entrada_de_datos = None
        check_modo_de_entrada_de_datos_respuesta = None
        repeticiones = 0
        log_valores_variable_principal = []
        while check_repetir:
            if check_repetir_respuesta is None: # Primera respuesta
                print('¿Quieres trabajar varios valores con la misma ecuación?')
                check_repetir_respuesta = input('Y/N\n')
                if any(letra == check_repetir_respuesta for letra in 'YySs'):
                        print('¿Prefieres entregar los valores en una tupla/lista?')
                        # print('Si respondes Y se te pedirá una tupla para cada valor (todas del mismo tamaño para cada variable). Sino, el programa repetirá el bucle principal para que ingreses todos los valores.')
                        check_modo_de_entrada_de_datos_respuesta = input('Y/N\n')
                        if any(letra == check_modo_de_entrada_de_datos_respuesta for letra in 'YySs'):
                            check_repetir = False
                            check_modo_de_entrada_de_datos = True
                        else:
                            check_repetir = True
                            check_modo_de_entrada_de_datos = False
                else:
                    check_repetir = False
                    check_modo_de_entrada_de_datos = False
            else:
                print('¿Quieres introducir mas valores?')
                check_repetir_respuesta = input('Y/N\n')
                if not any(letra == check_repetir_respuesta for letra in 'YySs'):
                    break # Finaliza el programa


            # Asignacion valores de la variable principal dependiendo del modo
            if not check_modo_de_entrada_de_datos: # Modo normal
                variables[variable_principal] = [variables[variable_principal][0], 0, 0]
            else: # Modo tupla
                variables[variable_principal] = [variables[variable_principal][0], [], []]
            

            # Almacenamiento de variables e input de errores
            cantidad_de_datos = None
            for var in variables_en_eq:
                if var != variables[variable_principal][0]:
                    if not check_modo_de_entrada_de_datos: # Si estamos en modo normal
                        cantidad_de_datos = 1
                        while True: # Bucle de peticion
                            try:
                                valor_nominal = float(input(f'Ingresa el VALOR asociado a la variable {var}: '))
                                error_asociado = float(input(f'Ingresa el ERROR asociado a la variable {var}: '))
                                while error_asociado < 0:
                                    print('Ingresa un error positivo.')
                                    error_asociado = float(input(f'Ingresa el ERROR asociado a la variable {var}: '))
                                variables[str(var)] = [var, valor_nominal, error_asociado]
                                break # Si se ejecuta sin error, sal del bucle de peticion y pasa al siguiente valor
                            except ValueError as error:
                                print('Ingresa un valor valido.') # Pide los datos otra vez
                    else: # Si ingresamos tupla/lista
                        while True: # Bucle de peticion
                            valor_nominal = ast.literal_eval(input(f'Ingresa los VALORES asociado a la variable {var} en una tupla/lista (separados por coma): '))
                            error_asociado = ast.literal_eval(input(f'Ingresa los ERRORES asociado a la variable {var} en una tupla/lista (separados por coma): '))
                            if not isinstance(valor_nominal, (list, tuple)) or not isinstance(error_asociado, (list, tuple)):
                                print('Ingresa una lista o una tupla. (pueden ser valores separados por coma, con o sin parentesis y con o sin corchetes)')
                                continue # Pide los datos otra vez
                            if len(valor_nominal) != len(error_asociado):
                                print('Cada dato se debe corresponder con un error.')
                                continue # Pide los datos otra vez
                            if cantidad_de_datos is None:
                                cantidad_de_datos = len(valor_nominal)
                            else:
                                if len(valor_nominal) != cantidad_de_datos or len(error_asociado) != cantidad_de_datos:
                                    print('Todas las variables deben tener la misma cantidad de datos.')
                                    print(f'Cantidad de datos por variable: {cantidad_de_datos}')
                                    continue # Pide los datos otra vez
                            try:
                                valor_nominal = [float(valor) for valor in valor_nominal]
                                error_asociado = [float(valor) for valor in error_asociado]
                                for num in error_asociado:
                                    if num < 0:
                                        print('Ingresa errores positivos')
                                        continue # Pide los datos otra vez
                                variables[str(var)] = [var, valor_nominal, error_asociado]
                                break # Si se ejecuta sin error, sal del bucle de peticion y pasa al siguiente valor
                            except ValueError:
                                print('Ingresa un valor valido') # Pide los datos otra vez


            # Calculo de derivadas parciales
            for var in variables:
                derivada_parcial_asociada = eq_input.rhs.diff(variables[var][0])
                variables[var].append(derivada_parcial_asociada)


            # Calculo valor/es nominal
            if check_modo_de_entrada_de_datos == False:
                diccionario_de_sustitucion = {dato[0] : dato[1] for dato in variables.values() if dato[0] != variables[variable_principal][0]}
                variables[variable_principal][1] = float(eq_input.rhs.subs(diccionario_de_sustitucion).evalf())
            else:
                for i in range(cantidad_de_datos):
                    diccionario_de_sustitucion = {dato[0] : dato[1][i] for dato in variables.values() if dato[0] != variables[variable_principal][0]}
                    variables[variable_principal][1].append(float(eq_input.rhs.subs(diccionario_de_sustitucion).evalf()))


            # Setup dependiendo del modo
            if check_modo_de_entrada_de_datos == False:
                error_calculado = 0
            else:
                error_calculado = []
                calculos_intermedios_por_variable_para_error = {}
                for i in range(cantidad_de_datos):
                    error_calculado.append(0)
                for var in variables:
                    if var != variable_principal:
                        calculos_intermedios_por_variable_para_error[var] = []


            # Calculo de errores al cuadrado
            for var in variables:
                if variables[var][0] == variables[variable_principal][0]: # Checar si es la variable principal para no incluirla en el calculo
                    continue
                if check_modo_de_entrada_de_datos == False:
                    error_calculado += (variables[var][2] * variables[var][3])**2
                else:
                    for i in range(cantidad_de_datos):
                        calculos_intermedios_por_variable_para_error[var].append((variables[var][2][i] * variables[var][3])**2)
            if check_modo_de_entrada_de_datos == True:
                for i in range(cantidad_de_datos):
                    for var in variables:
                        if variables[var][0] == variables[variable_principal][0]: # Checar si es la variable principal para no incluirla en el calculo
                            continue
                        error_calculado[i] += calculos_intermedios_por_variable_para_error[var][i]
                

            # Raiz cuadrada al error para finalizar el calculo
            if check_modo_de_entrada_de_datos == False:
                error_calculado = sp.sqrt(error_calculado)
            else:
                error_calculado = [sp.sqrt(valor) for valor in error_calculado]


            # Asignacion de error/es a la variable principal
            if check_modo_de_entrada_de_datos == False:
                error_calculado = float(error_calculado.subs(diccionario_de_sustitucion).evalf())
            else:
                for i in range(cantidad_de_datos):
                    diccionario_de_sustitucion = {dato[0] : dato[1][i] for dato in variables.values() if dato[0] != variables[variable_principal][0]}
                    error_calculado[i] = float(error_calculado[i].subs(diccionario_de_sustitucion).evalf())
            variables[variable_principal][2] = error_calculado
            
            valores_nominales_totales_obtenidos = []
            errores_totales_obtenidos = []
            # Presentacion de resultados
            print(f'Se han obtenido los siguientes valores para {variable_principal}:')
            if check_modo_de_entrada_de_datos == False:
                print(f'Valor principal: {variables[variable_principal][1]}; Error calculado: {variables[variable_principal][2]}')
                print(f'Resultado final: {variable_principal} = {variables[variable_principal][1]} ± {variables[variable_principal][2]}')
                print(f'Latex para copiar y pegar: {GriegoALatex(variable_principal)} = {variables[variable_principal][1]} \\pm {variables[variable_principal][2]}')
                log_valores_variable_principal.append(variables[variable_principal][1:3])
            else:
                for i in range(cantidad_de_datos):
                    print(f'Iteracion {i+1}: {variable_principal} = {variables[variable_principal][1][i]} ± {variables[variable_principal][2][i]}')
                print(f'Valor nominal promedio y suma por cuadratura de errores para {variable_principal}: {np.mean(np.array(variables[variable_principal][1]))} ± {np.sqrt(suma_en_cuadratura(np.array(variables[variable_principal][2]))**2 + desviacion_estadistica(np.array(variables[variable_principal][1]))**2)}')
            repeticiones += 1
        if repeticiones > 1 and check_modo_de_entrada_de_datos == False:
            print('Resumen de la sesion:')
            for (i, valores) in enumerate(log_valores_variable_principal):
                print(f'Iteracion {i+1}: {variable_principal} = {valores[0]} ± {valores[1]}')
                valores_nominales_totales_obtenidos.append(valores[0])
                errores_totales_obtenidos.append(valores[1])
            valores_nominales_totales_obtenidos, errores_totales_obtenidos = np.array(valores_nominales_totales_obtenidos), np.array(errores_totales_obtenidos)
            print(f'Valor nominal promedio y suma por cuadratura de errores para {variable_principal}: {np.mean(valores_nominales_totales_obtenidos)} ± {np.sqrt(suma_en_cuadratura(errores_totales_obtenidos)**2 + desviacion_estadistica(valores_nominales_totales_obtenidos)**2)}')
        print('Volver al menu?')
        pregunta_usuario = input('Y/N\n')
        if not any(letra == pregunta_usuario for letra in 'YySs'):
            raise SystemExit(1)
    elif modo_programa == '2':
        awd = 1
    elif modo_programa == 'Exit':
        raise SystemExit(1)
    else:
        print('Elija una opcion correcta')
        continue