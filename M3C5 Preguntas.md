# ¿Qué es un condicional?
Una condicional es una estructura que usaremos para que nos devuelva verdadero (True) o falso (False) y decidir que haremos en cada opción.
Para ello usaremos if y alse principalmente. if es como decir: si se cumple la norma haz lo que hay en la siguiente línea, alse si no se cumple el if anterior haz lo siguiente. Para entenderlo mejor pensemos que vamos a hacer la compra para otra persona y nos dice:
>Si hay leche compra dos
>
Esto en codigo seria:
```
if hay_leche:
    print("Compra 2")
```
>Si hay leche compra 2 si no hay compra pan.
>
En codigo seria:
```
if hay_leche:
    print("Compra 2")
else:
    print("Compra pan")
```
Para probarlo completamente podemos usar hay_leche = True o False dependiendo de si hay leche o no
```
hay_leche = True

if hay_leche:
    print("Compra 2")
else:
    print("Compra pan")
```
Nos devolveras Compra 2

En los condicionales podremos usar operadores de comparación:

- `==` igual a  
- `!=` distinto de  
- `>` mayor que  
- `<` menor que  
- `>=` mayor o igual  
- `<=` menor o igual 

# ¿Cuáles son los diferentes tipos de bucles en Python? ¿Por qué son útiles?
Los bucles permiten repetir un bloque de código varias veces. Hay dos tipos de bucles **'for'** y **'while'** básicamente los dos hace lo mismo pero hay que tener cuidado con cuando utilizar uno u otro.
Lo primero que debemos pensar es en: se repite un numero de veces o se repite siempre hasta que se cumpla una regla.

En el caso de repetirse un numero de veces concreto, utilizaremos 'For' o también llamado 'for in'. La sintaxis es muy sencilla por ejemplo: `for numero in numeros` esto nos devolverá uno a uno todos los elementos definidos dentro de numeros.

Lo primero que haremos es definir numeros, he elegido numeros por la sencilla razón de que va a tener una lista con numeros en su interior, pero esto se puede usar con nombres, etc...
```
numeros = [1, 2, 3, 4, 5]
```
Le añadiremos la sintaxis del ejemplo para que nos muestre uno a uno todo lo que hay en el interior, y añadiremos un `print` para que nos lo mueste.
```
numeros = [1, 2, 3, 4, 5]

for numero in numeros:
    print(numero)
```
Una buena practica para poner nombres a la variable y a los elementos dentro de ella es es utilizar el plural para la variable y el singular para los elementos.

En el caso de hacer un bucle siempre que se cumpla una condición usaremos `while ` la sintaxis seria por ejemplo: `while numeros < 5 ` que seria como decir, mientras numeros sea menor que cinco. Primero definiremos cual es el valor de 'numeros' en este caso sera cero, luego empezaremos con el bucle de la sintaxis antes mencionada: mientras numeros sea menor que cinco, a continuacion le diremos que nos lo muestre con un print y por ultimo le diremos que sume uno a numeros con ` += 1 `.
```
numeros = 0

while numeros < 5:
    print(numeros)
    numeros += 1
```
Asi hara un bucle siempre que numeros tenga un valor menor que cinco.
Esta es la menos usada, pero es útil en aplicaciones en las que hay que acertar un numero o similares, el bucle se repetirá siempre y cuando no acierte el nuemero.


# ¿Qué es una lista por comprensión en Python?

Es una forma corta de crear una lista nueva partiendo de otra. Pongamos como ejemplo que tenemos una lista con numeros del uno al cinco y queremos elevar al cuadrado todos los números tendríamos que hacer un bucle for con append.
```
numeros = [1, 2, 3, 4, 5]
cuadrados = []
for numero in numeros:
    cuadrados.append(numero ** 2)
```
Con una lista de compresión haremos lo mismo, pero en menos líneas de código.
```
numeros = [1, 2, 3, 4, 5]
cuadrados = [numero ** 2 for numero in numeros]
```
Ahora si llamamos a numeros `print(numeros)` nos dará la lista que ya estaba en un principio, pero si llamamos a cuadrados `print(cuadrados)` nos devolverá una lista nueva con la lita numeros elevada al cuadrado.

# ¿Qué es un argumento en Python?
Un argumento es lo que le entregas a una función cuando la llamas para que funcione, por ejemplo:
```
def saludar(nombre):
    print("Hola", nombre)
    saludar("Carlos")
```
En este caso el argumento de la función es "Carlos". y nos devolverá "Hola, Carlos" cambiando el argumento dado por nombre dentro de la función.

# ¿Qué es una función Lambda en Python?

Es una forma corta y rápida de escribir funciones sin un nombre especifico y habitualmente en un línea, la diferencia con una función normal es que lambda no tiene un nombre, y por lo tanto si no asignada a una variable, no sirve para nada.

Un ejemplo de lambda:
```
cuadrado = lambda x: x * x
print(cuadrado)
```
Cogerá el valor de x y lo multiplicara por x devolviéndonos x al cuadrado.

El uso suele ser: para funciones simples, funciones como `sorted` o crear reglas rápidas para ordenar.
Por lo contrario no se usa: si la lógica es compleja, si usaremos varia líneas diferentes o si tenemos que usar la función varias veces.



# ¿Qué es un paquete pip?

Son paquetes de código ya hecho por otras personas que nos facilitan no tener que escribir nosotros desde cero. por ejemplo, una muy conocida es `numpy` para trabajar con números complejos, pero tenemos muchísimas para diferentes usos. Para poder trabajar con paquetes pip lo primero seria instalarlo. Podemos instalar con `pip install` y el nombre del pip que vamos a utilizar.
```
pip install numpy
```
Una vez instalado podremos usarlo en nuestro código con:
```
import numpy
```
Pero lo mejor seria que mirases la documentación de cada paquete ya que te ayudara a entender su funcionamiento.

Unos de los mas usados serian:
* numpy - Para numeros complejos
* beautifulsoup4 - Extraer información de un HTML
* requests - Hacer peticiones a página web
* pandas - Trabajar con tablas como Excel
* pygame - Hacer juegos
