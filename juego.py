import random

num = random.randint(1, 100)

print("¡Bienvenido al juego de adivinar el número!")
print("1. Fácil (10 intentos)")
print("2. Medio (5 intentos)")
print("3. Difícil (3 intentos)")

modo = input("Escoge tu modo: ")

if modo == "1":
    intentos = 10
elif modo == "2":
    intentos = 5
else:
    intentos = 3

for i in range(intentos):
    intento = int(input(f"Intento {i+1}/{intentos}: "))

    if intento == num:
        print("🎉 ¡Ganaste!")
        break
    elif intento < num:
        print("El número es mayor")
    else:
        print("El número es menor")
else:
    print(f" Se acabaron los intentos. El número era {num}")