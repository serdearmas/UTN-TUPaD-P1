# Trabajo Practico 1 - Estructuras secuenciales
# Programacion I

# Ejercicio 1 - Hola Mundo
print("¡Hola Mundo!")

# Ejercicio 2 - Saludo personalizado
nombre = input("Ingrese su nombre: ")
print(f"¡Hola {nombre}!")

# Ejercicio 3 - Presentacion con datos ingresados
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
residencia = input("Ingrese su lugar de residencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {residencia}")

# Ejercicio 4 - Area y perimetro de un circulo
radio = float(input("Ingrese el radio del circulo: "))
pi = 3.14159
area = pi * radio ** 2
perimetro = 2 * pi * radio
print(f"El area del circulo es: {area:.2f}")
print(f"El perimetro del circulo es: {perimetro:.2f}")

# Ejercicio 5 - De segundos a horas
segundos = float(input("Ingrese una cantidad de segundos: "))
horas = segundos / 3600
print(f"La cantidad equivale a {horas:.2f} horas")

# Ejercicio 6 - Tabla de multiplicar
numero = int(input("Ingrese un numero entero: "))
print(f"Tabla de multiplicar del {numero}:")
print(f"{numero} x 0 = {numero * 0}")
print(f"{numero} x 1 = {numero * 1}")
print(f"{numero} x 2 = {numero * 2}")
print(f"{numero} x 3 = {numero * 3}")
print(f"{numero} x 4 = {numero * 4}")
print(f"{numero} x 5 = {numero * 5}")
print(f"{numero} x 6 = {numero * 6}")
print(f"{numero} x 7 = {numero * 7}")
print(f"{numero} x 8 = {numero * 8}")
print(f"{numero} x 9 = {numero * 9}")

# Ejercicio 7 - Operaciones con dos numeros
numero1 = int(input("Ingrese el primer numero entero distinto de cero: "))
numero2 = int(input("Ingrese el segundo numero entero distinto de cero: "))
suma = numero1 + numero2
division = numero1 / numero2
multiplicacion = numero1 * numero2
resta = numero1 - numero2
print(f"La suma es: {suma}")
print(f"La division es: {division}")
print(f"La multiplicacion es: {multiplicacion}")
print(f"La resta es: {resta}")

# Ejercicio 8 - Indice de masa corporal
altura = float(input("Ingrese su altura en metros: "))
peso = float(input("Ingrese su peso en kilogramos: "))
imc = peso / (altura ** 2)
print(f"Su indice de masa corporal es: {imc:.2f}")

# Ejercicio 9 - De Celsius a Fahrenheit
celsius = float(input("Ingrese la temperatura en grados Celsius: "))
fahrenheit = (9 / 5) * celsius + 32
print(f"La temperatura en Fahrenheit es: {fahrenheit:.2f}")

# Ejercicio 10 - Promedio de tres numeros
numero1 = float(input("Ingrese el primer numero: "))
numero2 = float(input("Ingrese el segundo numero: "))
numero3 = float(input("Ingrese el tercer numero: "))
promedio = (numero1 + numero2 + numero3) / 3
print(f"El promedio de los tres numeros es: {promedio:.2f}")
