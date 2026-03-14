from datetime import date 

print(date.today())
fechaHoy = date.today()
usuario = "usuario sin nombre"

while True:
    print("Menu de opciones")
    print("1. Ingresa tu nombre")
    print("2. Suma dos numeros")
    print("3. Quieres saber la fecha de hoy?")
    print("4. Salir")
    opcion = int(input("Elija una opción"))
    if opcion == 1:
        usuario = input("ingresa tu nombre:")
        print("hola",usuario,"bienvenido")
    elif opcion == 2:
        numero1 = float(input("ingrese el primer numero"))
        numero2 = float(input("ingrese el segundo numero"))
        resultado = numero1 + numero2
        print(usuario,"el resultado es:",resultado)
    elif opcion == 3:
        print(usuario,"la fecha es:",fechaHoy)
    elif opcion == 4:
        break
    else:
        print("Oye elige una opcion valida")