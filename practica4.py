numeros = []
pares = []
impares = []

i = 0

while i < 20:
    num = int(input("Ingresa un número: "))
    numeros.append(num)
    i = i + 1

numeros.sort()


i = 0
while i < len(numeros):
    if numeros[i] % 2 == 0:
        pares.append(numeros[i])
    else:
        impares.append(numeros[i])
    i = i + 1


i = 0
while i < len(numeros):
    veces = 0
    j = 0
    mostrado = False

    while j < i:
        if numeros[j] == numeros[i]:
            mostrado = True
        j = j + 1

    j = 0
    while j < len(numeros):
        if numeros[j] == numeros[i]:
            veces = veces + 1
        j = j + 1

    if veces > 1 and mostrado == False:
        print(numeros[i], "se repitió", veces, "veces")

    i = i + 1

print("\nLista completa ordenada:")
print(numeros)

print("\nNúmeros pares:")
print(pares)

print("\nNúmeros impares:")
print(impares)

