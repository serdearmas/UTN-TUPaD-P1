# Trabajo Practico Integrador - Programacion 1

#ejercicio 1
print("CAJA DEL KIOSCO")

nombre = input("Nombre del cliente: ")
while nombre == "" or not nombre.isalpha():
    print("Error: ingrese solamente letras.")
    nombre = input("Nombre del cliente: ")

cantidad = input("Cantidad de productos: ")
while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error: ingrese una cantidad entera mayor a cero.")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)
total_sin_descuento = 0
total_con_descuento = 0

for i in range(cantidad):
    precio = input("Precio del producto " + str(i + 1) + ": ")
    while not precio.isdigit():
        print("Error: ingrese un precio entero.")
        precio = input("Precio del producto " + str(i + 1) + ": ")

    precio = int(precio)
    descuento = input("Tiene descuento? (S/N): ").lower()

    while descuento != "s" and descuento != "n":
        print("Ingrese S o N.")
        descuento = input("Tiene descuento? (S/N): ").lower()

    total_sin_descuento = total_sin_descuento + precio

    if descuento == "s":
        precio = precio * 0.90

    total_con_descuento = total_con_descuento + precio

ahorro = total_sin_descuento - total_con_descuento
promedio = total_sin_descuento / cantidad

print("Total sin descuentos: $", total_sin_descuento)
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


#ejercicio 2
print("\nACCESO AL CAMPUS")

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0
acceso = False

while intentos < 3 and acceso == False:
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
    else:
        intentos = intentos + 1
        print("Error: credenciales invalidas.")

if acceso == False:
    print("Cuenta bloqueada.")
else:
    opcion = ""

    while opcion != "4":
        print("\n1. Ver estado de inscripcion")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje motivacional")
        print("4. Salir")

        opcion = input("Opcion: ")

        while not opcion.isdigit():
            print("Error: ingrese un numero valido.")
            opcion = input("Opcion: ")

        if int(opcion) < 1 or int(opcion) > 4:
            print("Error: opcion fuera de rango.")
        elif opcion == "1":
            print("Inscripto")
        elif opcion == "2":
            nueva_clave = input("Nueva clave: ")
            if len(nueva_clave) < 6:
                print("Error: minimo 6 caracteres.")
            else:
                confirmar = input("Confirme la nueva clave: ")
                if nueva_clave == confirmar:
                    clave_correcta = nueva_clave
                    print("Clave cambiada.")
                else:
                    print("Las claves no coinciden.")
        elif opcion == "3":
            print("Con esfuerzo y practica se puede lograr.")
        elif opcion == "4":
            print("Hasta luego.")


#ejercicio 3
print("\nAGENDA DE TURNOS")

operador = input("Nombre del operador: ")
while operador == "" or not operador.isalpha():
    print("Error: ingrese solamente letras.")
    operador = input("Nombre del operador: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

opcion = "0"

while opcion != "5":
    print("\n1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del dia")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Opcion incorrecta.")
        opcion = input("Opcion: ")

    if opcion == "1" or opcion == "2" or opcion == "3":
        dia = input("Dia (1=Lunes, 2=Martes): ")
        while not dia.isdigit() or (dia != "1" and dia != "2"):
            print("Ingrese 1 o 2.")
            dia = input("Dia (1=Lunes, 2=Martes): ")

    if opcion == "1":
        paciente = input("Nombre del paciente: ")
        while paciente == "" or not paciente.isalpha():
            print("Error: ingrese solamente letras.")
            paciente = input("Nombre del paciente: ")

        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("El paciente ya tiene un turno ese dia.")
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado.")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado.")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado.")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado.")
            else:
                print("No hay turnos disponibles.")
        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("El paciente ya tiene un turno ese dia.")
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado.")
            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado.")
            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado.")
            else:
                print("No hay turnos disponibles.")

    elif opcion == "2":
        paciente = input("Nombre del paciente a cancelar: ")
        while paciente == "" or not paciente.isalpha():
            print("Error: ingrese solamente letras.")
            paciente = input("Nombre del paciente a cancelar: ")

        encontrado = False
        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True
        else:
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado.")
        else:
            print("No se encontro ese paciente.")

    elif opcion == "3":
        if dia == "1":
            print("Agenda del Lunes:")
            for i in range(1, 5):
                if i == 1:
                    paciente = lunes1
                elif i == 2:
                    paciente = lunes2
                elif i == 3:
                    paciente = lunes3
                else:
                    paciente = lunes4
                if paciente == "":
                    print("Turno", i, "(libre)")
                else:
                    print("Turno", i, paciente)
        else:
            print("Agenda del Martes:")
            for i in range(1, 4):
                if i == 1:
                    paciente = martes1
                elif i == 2:
                    paciente = martes2
                else:
                    paciente = martes3
                if paciente == "":
                    print("Turno", i, "(libre)")
                else:
                    print("Turno", i, paciente)

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes2 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes3 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes4 != "":
            ocupados_lunes = ocupados_lunes + 1

        if martes1 != "":
            ocupados_martes = ocupados_martes + 1
        if martes2 != "":
            ocupados_martes = ocupados_martes + 1
        if martes3 != "":
            ocupados_martes = ocupados_martes + 1

        print("Lunes: ocupados", ocupados_lunes, "- disponibles", 4 - ocupados_lunes)
        print("Martes: ocupados", ocupados_martes, "- disponibles", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("El Lunes tiene mas turnos.")
        elif ocupados_martes > ocupados_lunes:
            print("El Martes tiene mas turnos.")
        else:
            print("Hay empate.")


#ejercicio 4
print("\nESCAPE ROOM: LA BOVEDA")

nombre_agente = input("Nombre del agente: ")
while nombre_agente == "" or not nombre_agente.isalpha():
    print("Error: ingrese solamente letras.")
    nombre_agente = input("Nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma == True and tiempo <= 3):
    print("\nEnergia:", energia, "Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Opcion: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Ingrese una opcion entre 1 y 3.")
        opcion = input("Opcion: ")

    if opcion == "1":
        forzar_seguidas = forzar_seguidas + 1
        energia = energia - 20
        tiempo = tiempo - 2

        if forzar_seguidas == 3:
            print("La cerradura se trabo. Se activo la alarma.")
            alarma = True
        elif alarma == True:
            print("La alarma sigue activa. No se puede abrir la cerradura.")
        elif energia < 40:
            riesgo = input("Riesgo de alarma. Elija un numero del 1 al 3: ")
            while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                riesgo = input("Ingrese 1, 2 o 3: ")
            if riesgo == "3":
                alarma = True
                print("Se activo la alarma.")
            else:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Cerradura abierta.")
        else:
            cerraduras_abiertas = cerraduras_abiertas + 1
            print("Cerradura abierta.")

    elif opcion == "2":
        forzar_seguidas = 0
        energia = energia - 10
        tiempo = tiempo - 3
        for i in range(4):
            codigo_parcial = codigo_parcial + "A"
            print("Hackeando... paso", i + 1)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas = cerraduras_abiertas + 1
            print("El panel se abrio. Una cerradura abierta.")

    elif opcion == "3":
        forzar_seguidas = 0
        energia = energia + 15
        if energia > 100:
            energia = 100
        tiempo = tiempo - 1
        if alarma == True:
            energia = energia - 10

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("La alarma bloqueo el sistema.")
        break

if cerraduras_abiertas == 3:
    print("VICTORIA. La boveda fue abierta.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA.")
elif alarma == True:
    print("DERROTA. Sistema bloqueado por alarma.")


#ejercicio 5
print("\nBIENVENIDO A LA ARENA")

nombre_jugador = input("Nombre del Gladiador: ")
while nombre_jugador == "" or not nombre_jugador.isalpha():
    print("Error: Solo se permiten letras.")
    nombre_jugador = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
danio_enemigo = 12
turno_jugador = True

while vida_jugador > 0 and vida_enemigo > 0:
    if turno_jugador == True:
        print("\n", nombre_jugador, "(HP:", vida_jugador, ")")
        print("Enemigo (HP:", vida_enemigo, ")")
        print("Pociones:", pociones)
        print("1. Ataque Pesado")
        print("2. Rafaga Veloz")
        print("3. Curar")

        opcion = input("Opcion: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: ingrese 1, 2 o 3.")
            opcion = input("Opcion: ")

        if opcion == "1":
            danio = float(ataque_pesado)
            if vida_enemigo < 20:
                danio = danio * 1.5
                print("Golpe critico!")
            vida_enemigo = vida_enemigo - danio
            print(f"Atacaste al enemigo por {danio} puntos de daño.")

        elif opcion == "2":
            print("Inicias una rafaga de golpes.")
            for i in range(3):
                vida_enemigo = vida_enemigo - 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_jugador = vida_jugador + 30
                pociones = pociones - 1
                print("Te curaste 30 puntos.")
            else:
                print("No quedan pociones.")

        if vida_enemigo > 0:
            vida_jugador = vida_jugador - danio_enemigo
            print("El enemigo te ataco por 12 puntos de daño.")

print("\nFIN DEL JUEGO")
if vida_jugador > 0:
    print("VICTORIA.", nombre_jugador, "ha ganado la batalla.")
else:
    print("DERROTA. Has caido en combate.")
