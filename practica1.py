tem = ""
a = int(input("Ingresa el primer numero: "))
b = int(input("Ingresa el segundo numero: "))
x = 1

result = 0

while x <= b:

    if x != b:
        tem += str(a) + ("+")
    else:
        tem += str(a)
    result += a
    x += 1

tem += ("=") + str(result)
print(tem)