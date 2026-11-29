v1.1
Ahora el código pide la variable principal antes de pedir los datos. (esa variable no se usaba para nada y era poco intuitivo)

Agregado el modo de recursion y de entregarle listas y/o tuplas al programa para tratar varios datos a la vez.
Modo recursion: Al darle que quieres tratar con mas de un dato a la vez y decir que no quieres entregar los datos como tupla o lista, el programa funcionara como funciona para una sola variable, pero se repetirá con la misma formula para no tener que poner la misma formula a cada rato.
Modo tupla: Al darle que quieres tratar con mas de un dato a la vez y decir que quieres entregar los datos como tupla o lista, el programa te pedirá una tupla/lista por cada variable y error, donde cada posición de la lista representará una instancia de medición (los 1ros datos se calculan junto con los 1ros, los 2dos con los 2dos y así). Es una forma más rápida de tratar con varios datos a la vez.


v1.2
Código modularizado internamente para facilitar la utilización e implementación de nuevas cosas

Agregada la opción de obtener los datos desde un archivo CSV y de exportar los resultados a un archivo CSV.


v1.3
Aregegado el modo "Ajuste de curvas", que permite ajustar parámetros a la curva que se le ingrese con los valores dados. Esta opción no es una regresión lineal simple, sino que es más potente. Es capaz de ajustar los parámetros para cualquier tipo de curva, no solamente curvas lineales, ya que utiliza la función curve_fit de scipy. En la función se le ingresan los valores de error a las variables para que pondere con mayor peso los valores con menor error.

Agregado el modo "Generar grafico entre dos variables desde csv" en su forma básica. Hace lo que dice el título, desde un csv permite generar un gráfico entre dos variables una contra la otra para verificar si siguen algún comportamiento esperado. En el futuro se espera agregar un .cfg que permita customizar la salida de la función generar_grafico() para cambiar la forma de entrada limitada que tiene ahora mismo. Así, hacer gráficos entre variables será mucho más fácil y no habrá que crear un archivo nuevo para eso cada vez.

Se empezó a implementar pero está deshabilitado el modo "Generar grafico evaluando ecuacion", que permitirá en un futuro evaluar una función desde los datos de un csv para generar un gráfico de esa forma.

Ahora el codigo utiliza arrays de python en vez de listas si la cantidad de datos a tratar es mayor a 1 para que las evaluaciones sean más rápidas
Se agregó la clase Variable en el código y se hizo un rework a algunas funciones para hacerlas funcionar en los nuevos modos

Se implementaron algunas nuevas dependencias miscelaneas y se modificó el Setup.bat para hacerlo más inteligente. Ahora arregla las direcciones de la venv por si mueves la carpeta de sitio, junto con actualizar automáticamente y descargar los requisitos que no tengas instalados en la venv.

Ahora el código utiliza rich para implementar colores a la consola.

Con las nuevas versiones del programa empezare a agregar scripts extras de utilidades en la carpeta de de "Scripts extras, si no les interesan bórrenlos, no afectan en nada al programa principal.
En el archivo de pruebas hay sets de datos de prueba utilizados para probar el programa y que de el output que corresponda, junto con versiones pasadas del programa. Estas cosas pueden ser eliminadas, aunque recomiendo no eliminar los casos de prueba para que puedas probar que tu instalación del programa funciona bien.