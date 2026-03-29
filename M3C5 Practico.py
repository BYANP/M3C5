# Ejercicio 1

for numero in range(1, 11):
    print(numero)

# Ejercico 2

def suma(a, b, c):
    return a + b + c
  
resultado = suma(2, 3, 4)
print(resultado) 

# Ejercicio 3

suma = lambda a, b, c: a + b + c

resultado_lamda = suma(2, 3, 4)
print(resultado_lamda)

# Ejercicio 4

nombre = 'Enrique'
lista_nombre = ('Jessica', 'Paul', 'George', 'Henry', 'Adán')

if nombre in lista_nombre:
    print(f"{nombre} esta en la lista.")
else:
    print(f"{nombre} no esta en la lista.")