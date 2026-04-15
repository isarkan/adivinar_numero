import random

num = random.randint(1, 100)

print("¡Bienvenido al juego de adivinar el número!")
print("Quieres jugar en modo:")
print("1. Fácil")
print("2. Medio")
print("3. Difícil")

modo = input("Escoge tu modo (1, 2 o 3): ")

if modo == "1":
    intentos = 10
elif modo == "2":
    intentos = 5
else:
    intentos = 3

for i in range(intentos):
    intento = int(input(f"Intento {i+1}/{intentos} - Escribe un número: "))

    if intento == num:
        print("¡Felicidades! Has adivinado el número.")
        break
    else:
        print("¡Inténtalo de nuevo!")

print(f"El número era: {num}")