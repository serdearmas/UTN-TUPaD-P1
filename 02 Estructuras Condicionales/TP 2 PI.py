# Trabajo Practico 2 - Estructuras condicionales
# Programacion I
# Los ejercicios estan separados para poder identificarlos facilmente.

# Ejercicio 1 - Mayoria de edad
edad = int(input("Ingrese su edad: "))

if edad >= 18:
    print("Es mayor de edad")


# Ejercicio 2 - Aprobado o desaprobado
nota = float(input("Ingrese su nota: "))

if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")


# Ejercicio 3 - Numero par
numero = int(input("Ingrese un numero entero: "))

if numero % 2 == 0:
    print("Ha ingresado un numero par")
else:
    print("Por favor, ingrese un numero par")


# Ejercicio 4 - Categoria segun la edad
edad = int(input("Ingrese su edad: "))

if edad < 12:
    print("Nino/a")
elif edad < 18:
    print("Adolescente")
elif edad < 30:
    print("Adulto/a joven")
else:
    print("Adulto/a")


# Ejercicio 5 - Longitud de la contrasena
contrasena = input("Ingrese una contrasena: ")

if len(contrasena) >= 8 and len(contrasena) <= 14:
    print("Ha ingresado una contrasena correcta")
else:
    print("Por favor, ingrese una contrasena de entre 8 y 14 caracteres")


# Ejercicio 6 - Consumo de energia
consumo = float(input("Ingrese el consumo mensual de energia en kWh: "))

if consumo < 150:
    print("Consumo bajo")
elif consumo <= 300:
    print("Consumo medio")
else:
    print("Consumo alto")

if consumo > 500:
    print("Considere medidas de ahorro energetico")


# Ejercicio 7 - Frase terminada en vocal
frase = input("Ingrese una frase o palabra: ")

if frase != "" and frase[-1] in "aeiouAEIOU":
    frase = frase + "!"

print(frase)


# Ejercicio 8 - Nombre en mayusculas o minusculas
nombre = input("Ingrese su nombre: ")
opcion = int(input("Elija una opcion (1, 2 o 3): "))

if opcion == 1:
    print(nombre.upper())
elif opcion == 2:
    print(nombre.lower())
elif opcion == 3:
    print(nombre.title())
else:
    print("Opcion no valida")


# Ejercicio 9 - Escala de Richter
magnitud = float(input("Ingrese la magnitud del terremoto: "))

if magnitud < 3:
    print("Muy leve")
elif magnitud < 4:
    print("Leve")
elif magnitud < 5:
    print("Moderado")
elif magnitud < 6:
    print("Fuerte")
elif magnitud < 7:
    print("Muy fuerte")
else:
    print("Extremo")


# Ejercicio 10 - Estaciones del ano
hemisferio = input("Ingrese el hemisferio (N/S): ").upper()
mes = int(input("Ingrese el numero del mes (1 al 12): "))
dia = int(input("Ingrese el dia del mes: "))

if hemisferio != "N" and hemisferio != "S":
    print("Hemisferio no valido")
elif mes < 1 or mes > 12 or dia < 1 or dia > 31:
    print("Fecha no valida")
else:
    if (mes == 12 and dia >= 21) or mes == 1 or mes == 2 or (mes == 3 and dia <= 20):
        if hemisferio == "N":
            print("Invierno")
        else:
            print("Verano")
    elif (mes == 3 and dia >= 21) or mes == 4 or mes == 5 or (mes == 6 and dia <= 20):
        if hemisferio == "N":
            print("Primavera")
        else:
            print("Otono")
    elif (mes == 6 and dia >= 21) or mes == 7 or mes == 8 or (mes == 9 and dia <= 20):
        if hemisferio == "N":
            print("Verano")
        else:
            print("Invierno")
    else:
        if hemisferio == "N":
            print("Otono")
        else:
            print("Primavera")
