x = int(input("Ingresa el número para ver su tabla de multiplicar: "))

print(f"\nTabla de multiplicar del {x}:")

for i in range(1, 11):
    print(f"{x} x {i} = {x * i}")
