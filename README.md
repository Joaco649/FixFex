¡¡¡¡IMPORTANTE LEER!!!!! Este programa requiere las librerías lark, antlr4-python3-runtime (VERSION 4.11 O 4.11.1, NO FUNCIONA CON OTRA VERSION) y symengine junto con sympy para funcionar.

Estas librerías se instalan en su version correcta automáticamente dentro de un entorno virtual separado de python que se crea al ejecutar el Setup.bat.

Ejecuta Setup.bat cuando quieras c:, permite actualizar las direcciones internas de la venve y actualizar las dependencias necesarias, junto con instalar las faltantes.
¡NO ABRAS EL PROGRAMA DESDE EL ARCHIVO DE PYTHON, SIEMPRE ABRELO DESDE EL Propagación_de_errores.bat! (abrelo de tal forma que se active la venv, puedes abrirlo desde VSCode abriendo el folder primero y corriendo el archivo desde ahi, eso activa la venv automáticamente)

Esto es porque sino no se ejecuta el entorno virtual que se creó en el setup con las librerías descargadas en su version correcta, si no que abres el programa con tu python global (el de tu computador). Si no quieres usar el entorno virtual, descarga la versión correcta de la librería en tu entorno global de python.



Planeo meterle más cosas así que si le hago una actualización significativa al programa volveré a subir el archivo por el grupo. Si les interesa personalmente me pueden escribir y les mando la última versión que tenga yo disponible.

Si encuentran bugs pls escríbanme. Siempre lo reviso cuando cambio algo para verificar que no de datos erróneos pero siempre se puede haber pasado algún bug...

Tiempo invertido: 60+ horas (perdí la cuenta)
Código hecho por humanos :)
version v1.3




Notas sobre uso:
El programa acepta ecuaciones en formato latex normal (sin $$) o en formato escrito de python común.
Ejemplo de ecuación escrita en latex que el programa reconocerá:
\rho = \frac{m}{\pi \cdot r^2 \cdot h}
Ejemplo de ecuación escrita en formato normal que el programa reconocerá:
V = pi * (r ** 2) * h

El programa acepta integrales y derivadas tanto en el formato latex como el formato de texto normal.

Para texto normal, integrate(expresión, variable) integra la expresión con respecto a la variable indicada y diff(expresión, variable, n) deriva la expresión con respecto a la variable n veces. Estos son los comandos de sympy para integrar y diferenciar.

En los casos de prueba se puede ver ejemplos de la syntaxis, además de como hacer integrales definidas. 