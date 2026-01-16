
def suma():
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    print("Resultado de la suma:", a + b)


def resta():
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    print("Resultado de la resta:", a - b)


def multiplicacion():
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    print("Resultado de la multiplicación:", a * b)


def division():
    a = float(input("Ingresa el primer número: "))
    b = float(input("Ingresa el segundo número: "))
    if b != 0:
        print("Resultado de la división:", a / b)
    else:
        print("Error: No se puede dividir entre cero")


def menu():
    print("\n--- MENÚ ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")


opcion = 0

while opcion != 5:
    menu()
    opcion = int(input("Elige una opción: "))

    if opcion == 1:
        suma()
    elif opcion == 2:
        resta()
    elif opcion == 3:
        multiplicacion()
    elif opcion == 4:
        division()
    elif opcion == 5:
        print("Saliendo del programa...")
    else:
        print("Opción no válida, intenta de nuevo")

