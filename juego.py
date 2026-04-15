import random

def jugar():
    print("\n🎮 ===== JUEGO: ADIVINA EL NÚMERO =====")
    print("Selecciona dificultad:")
    print("1. Fácil (10 intentos)")
    print("2. Medio (5 intentos)")
    print("3. Difícil (3 intentos)")

    # Selección del nivel
    while True:
        modo = input("Escoge tu modo (1, 2 o 3): ")
        if modo in ["1", "2", "3"]:
            break
        print("Opción inválida, intenta otra vez.")

    if modo == "1":
        intentos = 10
    elif modo == "2":
        intentos = 5
    else:
        intentos = 3

    numero = random.randint(1, 100)
    puntaje = intentos * 10

    for i in range(intentos):
        try:
            intento = int(input(f"\nIntento {i+1}/{intentos}: "))
        except ValueError:
            print("Debes escribir un número.")
            continue

        if intento == numero:
            print("¡Felicidades! Adivinaste el número.")
            print(f"Puntaje final: {puntaje}")
            return puntaje

        elif intento < numero:
            print("El número es mayor.")
        else:
            print("El número es menor.")

        puntaje -= 10

    print(f"\nSe acabaron los intentos. \nEl número era {numero}")
    print("Puntaje final: 0")
    return 0


# Programa principal
puntaje_total = 0

while True:
    puntaje_total += jugar()
    print(f"\nPuntaje acumulado: {puntaje_total}")

    otra = input("\n¿Quieres volver a jugar? (s/n): ").lower()
    if otra != "s":
        print("\nGracias por jugar.")
        print(f"Puntaje total conseguido: {puntaje_total}")
        break