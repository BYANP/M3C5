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
Para probarlo completamente podemos usar `hay_leche =` `True` o `False` dependiendo de si hay leche o no.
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

Hay que tener mucho cuidado con este ultimo tipo de bucle ya que se repetira eternamente simpre que se cumpla la condicion, el ejemplo mas rapido para ver esto seria:

```
while True:
    print("Este bucle se repetira siempre si no actualizas la variable.")
```

Tambien decir que en formulas mas complejas podemos anidar bucles.
```
numeros = 0

while numeros < 5:
    print("numero:", numeros)
    
    for segundo_numero in range(3):
        print("   dentro del for:", segundo_numero )
    
    numeros += 1
```

En este caso por cada respuesta al bucle `while` se ejecutara un bucle `for` completo.


# ¿Qué es una lista por comprensión en Python?

Es una forma corta de crear una lista nueva partiendo de otra en una solo linea, combinando un bucle y opcionalmente una condición. Pongamos como ejemplo que tenemos una lista con numeros del uno al cinco y queremos elevar al cuadrado todos los números tendríamos que hacer un bucle `for` con `append`, pero podemos hacer lo mismo con una lista por comprensión .
```
numeros = [1, 2, 3, 4, 5]
cuadrados = []
for numero in numeros:
    cuadrados.append(numero ** 2)

print(numeros)    
print(cuadrados)
```

Con una lista de compresión haremos lo mismo, pero en menos líneas de código.
```
numeros = [1, 2, 3, 4, 5]
cuadrados = [numero ** 2 for numero in numeros]

print(numeros)    
print(cuadrados)
```
Ahora si llamamos a numeros `print(numeros)` nos dará la lista que ya estaba en un principio, pero si llamamos a cuadrados `print(cuadrados)` nos devolverá una lista nueva con la lista numeros elevada al cuadrado.Se ve que numeros queda intacta y cuadrados es una nueva lista con la transformación aplicada en una sola línea, sin necesidad de un bucle explícito ni append.

Tambien podremos agregar un `if` para filtrar, por ejemplo si solo queremos los pares.
```
numeros = [1, 2, 3, 4, 5]
cuadrados_pares = [numero ** 2 for numero in numeros if numero % 2 == 0]
print(cuadrados_pares)
```
Nos devolvera unicamente nos numoros pares, en este caso `4, 16`

# ¿Qué es un argumento en Python?
Un argumento es lo que le entregas a una función cuando la llamas para que funcione, por ejemplo:
```
def saludar(nombre):
    print("Hola", nombre)

saludar("Carlos")
```
Nos devolvera `"Hola, Carlos"`

En este caso `nombre`es el parametro que se cambiara por el argumento de la función que es `"Carlos"`. y nos devolverá "Hola, Carlos" cambiando el argumento dentro de saludar  por nombre dentro de la función.

Tambien podemos usar varios argumentos por ejemplo el nombre y un numero de usuario:
```
def saludar(nombre, numero_usuario):
    print(f"Hola {nombre}, tu usuarios es el{numero_usuario}.")

saludar("Carlos", 25)
saludar("Txema", 01)
```
Nos devolvera:
Hola Carlos, tu usuarios es el 25.
Hola Txema, tu usuarios es el 01.

Esto es asi porque asigna el primer elemento a nombre y el segundo a numero_usuario, se llaman argumentos posicionales.

Tambien podemos poner argumentos por defecto, para dar un valor inicial. Imaginemos que tiene que saludar al usuario pero el usuario aun no se ha logeado.
```
def saludar(nombre="amigo"):
    print("Hola", nombre)

saludar()
```


# ¿Qué es una función Lambda en Python?

Es una forma corta y rápida de escribir funciones sin un nombre especifico y  en un línea, la diferencia con una función normal es que lambda no tiene un nombre, y por lo tanto si no asignada a una variable, no sirve para nada. `lambda` siempre es replazable por `def`. Pondre el mismo ejemplo con ambas pra ver la diferencia:

Cogeremos un numero y lo elevaremos al cuadrado, para el ejemplo usaremos el 2.

Con `def`
```
def cuadrado(x):
    return x * x

print(cuadrado(2))
```

Lo mismo con `lambda`:
```
cuadrado = lambda x: x * x
print(cuadrado(2))
```
Cogerá el valor de `x` y lo multiplicara por `x` devolviéndonos `x` al cuadrado.

El uso suele ser: para funciones simples, funciones como `sorted()` `map()` `filter()` o crear reglas rápidas para ordenar.
Por lo contrario no se usa: si la lógica es compleja, si usaremos varia líneas diferentes o si tenemos que usar la función varias veces. Tampoco se puede usar bucles

Lambda intenta cumplir los valores [Zen de Python](https://tecnologia.euroinnova.com/zen-de-python) Haciendo el codigo mas simple, visible y práctico.





# ¿Qué es un paquete pip?

Son paquetes de código ya hecho por otras personas que nos facilitan no tener que escribir nosotros desde cero. por ejemplo, una muy conocida es `numpy` para trabajar con números complejos, pero tenemos muchísimas para diferentes usos. Para poder trabajar con paquetes pip lo primero seria instalarlo. Podemos instalar con `pip install` y el nombre del pip que vamos a utilizar.
```
pip install numpy
```
Tambien podemos desisntalar paquetes facilmente con:
```
pip uninstall nombre_pip
```
Para actualizar un PIP en concreto
```
pip install --upgrade nombre_pip
```
Tambien puede que nos encontremos con el caso que tenemos que importar/exportar varias dependencias,por ejmplo si estamos trabajando con un equipo y tenemos todos que tener las mismas dependecias. Para ello podremos ejecutaremos:
```
pip freeze > nombre_del.txt
```
Para poder exportar en un .txt todas las dependecias que tenemo enstaladas en nustro equipo. Si por lo contrario tenemos que importar ejecutaremos:

```
pip install -r nombre_del.txt
```

Todo puede ser ejecutado en cualquier terminal(Linux / MacOS), CMD o Powershell(Windows), dependiendo de tu S.O

Una vez instalado podremos usarlo en nuestro código con:
```
import nombre_pip
```
Pero lo mejor seria que mirases la documentación de cada paquete ya que te ayudara a entender su funcionamiento.

Unos de los mas usados serian:
* numpy - Para numeros complejos
* beautifulsoup4 - Extraer información de un HTML
* requests - Hacer peticiones a página web
* pandas - Trabajar con tablas como Excel
* pygame - Hacer juegos

Existe un repositorio donde puedes encontrar casi toddos los pip como [pypi org](https://pypi.org/) en este tipo de sitios tambien puedes subir tus propios pip.
