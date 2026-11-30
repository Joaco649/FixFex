# ***¡¡¡¡IMPORTANTE LEER!!!!! Este programa requiere las librerías lark, antlr4-python3-runtime (VERSION 4.11 O 4.11.1, NO FUNCIONA CON OTRA VERSION) y symengine junto con sympy para funcionar.***

Estas librerías se instalan en su version correcta automáticamente dentro de un entorno virtual separado de python que se crea al ejecutar ```Setup.bat```.


## Empezar el programa
Para dejar el programa operativo, lo unico que debes hacer es ejecutar el Setup.bat.

Este archivo es crucial y sin haberlo ejecutado con anterioridad no funcionara el programa. Una vez ejecutado el setup, descargada la venv y haberse descargado todos las dependencias, para ejecutar el programa debes abrir el archivo ```FixFex.bat``` para que el programa se ejecute dentro del entorno virtual.


## Como usar el programa
El programa actualmente posee cuatro modos, los cuales se seleccionan apretando los numeros correspondiente a cada modo y apretando enter.


### Notas sobre uso
El programa acepta ecuaciones en formato latex normal (sin \$\$) o en formato de ecuacion de python.

- Ejemplo de ecuación escrita en latex que el programa reconocerá:
```\rho = \frac{m}{\pi \cdot r^2 \cdot h}```

- Ejemplo de ecuación escrita en formato python que el programa reconocerá:
```V = pi * (r ** 2) * h```

El programa acepta integrales y derivadas tanto en el formato de ingreso de LaTeX como en el formato de ingreso de funcion de python.

Para el modo de ingreso de ecuacion de python, integrate(expresión, variable) integra la expresión con respecto a la variable indicada y diff(expresión, variable, n) deriva la expresión con respecto a la variable n veces. Estos son los comandos de sympy para integrar y diferenciar.

En los casos de prueba se puede ver ejemplos de la syntaxis, además de como hacer integrales definidas. 


## Informacion extra
Si encuentran bugs pls escríbanme. Siempre lo reviso cuando cambio algo para verificar que no de datos erróneos pero siempre se puede haber pasado algún bug...

Tiempo invertido: 60+ horas (perdí la cuenta)
Código hecho por humanos :)
version v1.3
