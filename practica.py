from datetime import date 

#print(date.today())
fechaHoy = date.today()
usuario = "usuario sin nombre"
edad = 0
genero = ""
while True:
    print("Menu de opciones")
    print("1. ¿Cómo te llamas?")
    print("2. ¿Cuántos años tienes?")
    print("3. ¿con cual genero te identificas?")
    print("4. ¿cómo te sientes en este momento?")
    print("5.Si 1 es mínimo y 5 es máximo ¿cómo calificarias tu estado de animo actual?")

    opcion = int(input("Elija una opción"))
    if opcion == 1:
        usuario = input("ingresa tu nombre: ")
        print("hola   ", usuario, "¡que gusto tenerte aqui!")
    elif opcion == 2:
        print(usuario," :")
        edad = int(input(" cuantos años tienes? "))
        print(usuario," tienes ",edad," años")
    elif opcion == 3:
        print(usuario," Ingresa tu genero: ")
        print("1. Femenino")
        print("2. Masculino")
        print("3. Prefiero no decirlo")
        seleccion = int(input("Con cual te identificas? "))
        if seleccion == 1:
            genero = "F"
        elif seleccion == 2:
            genero = "M"
        elif seleccion == 3:
            genero = "NR"
        else:
            genero = "NR"
        print(usuario," tu genero es: ",genero)
    elif opcion == 4:
        print("usuario como te sientes en este")
        print("1. feliz")
        print("2. tranquilo")
        print("3. ansioso")
        print("4. triste")
        print("5. estresado")
        emocion = int(input("Selecciona"))
        if emocion == 1:
            print("Qué bonito sentirte así, disfruta este momento y sigue aprendiendo.")
        elif emocion == 2:
            print("Estás en calma, es un gran estado para comprender y avanzar.")
        elif emocion == 3:
            print("Respira, vas paso a paso y todo se irá aclarando.")
        elif emocion == 4:
            print("Está bien sentirte así, aprender también incluye cuidar el corazón.")
        elif emocion == 5:
            print("Haz una pausa, incluso descansar también es aprender.")
        else:
            print("Elige una opción válida.")

            break