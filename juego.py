import tkinter as tk
from tkinter import messagebox
import random


class JuegoAdivinaNumero:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Adivina el Número")
        self.root.geometry("500x420")
        self.root.resizable(False, False)

        self.numero = 0
        self.intentos_max = 0
        self.intentos_usados = 0
        self.puntaje_total = 0
        self.puntaje_partida = 0

        self.crear_interfaz()

    def crear_interfaz(self):
        titulo = tk.Label(self.root, text="🎯 Adivina el Número", font=("Arial", 20, "bold"))
        titulo.pack(pady=15)

        self.info = tk.Label(self.root, text="Selecciona dificultad para comenzar", font=("Arial", 12))
        self.info.pack(pady=5)

        frame_niveles = tk.Frame(self.root)
        frame_niveles.pack(pady=10)

        tk.Button(frame_niveles, text="Fácil", width=12, command=lambda: self.iniciar_juego(10)).grid(row=0, column=0, padx=5)
        tk.Button(frame_niveles, text="Medio", width=12, command=lambda: self.iniciar_juego(5)).grid(row=0, column=1, padx=5)
        tk.Button(frame_niveles, text="Difícil", width=12, command=lambda: self.iniciar_juego(3)).grid(row=0, column=2, padx=5)

        self.entrada = tk.Entry(self.root, font=("Arial", 16), justify="center")
        self.entrada.pack(pady=20)

        self.boton_probar = tk.Button(self.root, text="Probar número", state="disabled", command=self.verificar)
        self.boton_probar.pack(pady=10)

        self.resultado = tk.Label(self.root, text="", font=("Arial", 13))
        self.resultado.pack(pady=10)

        self.score = tk.Label(self.root, text="🏆 Puntaje total: 0", font=("Arial", 12, "bold"))
        self.score.pack(pady=15)

        tk.Button(self.root, text="🔄 Reiniciar partida", command=self.reiniciar_partida).pack(pady=5)

    def iniciar_juego(self, intentos):
        self.numero = random.randint(1, 100)
        self.intentos_max = intentos
        self.intentos_usados = 0
        self.puntaje_partida = intentos * 10
        self.boton_probar.config(state="normal")
        self.resultado.config(text="Juego iniciado, adivina del 1 al 100")
        self.info.config(text=f"Intentos disponibles: {self.intentos_max}")
        self.entrada.delete(0, tk.END)

    def verificar(self):
        valor = self.entrada.get().strip()

        if not valor.isdigit():
            messagebox.showwarning("Dato inválido", "Ingresa un número válido")
            return

        intento = int(valor)
        self.intentos_usados += 1

        if intento == self.numero:
            self.puntaje_total += self.puntaje_partida
            self.resultado.config(text=f"🎉 ¡Ganaste! El número era {self.numero}")
            self.score.config(text=f"🏆 Puntaje total: {self.puntaje_total}")
            self.boton_probar.config(state="disabled")
            self.preguntar_reinicio()
            return

        if intento < self.numero:
            self.resultado.config(text="⬆️ El número es mayor")
        else:
            self.resultado.config(text="⬇️ El número es menor")

        self.puntaje_partida -= 10
        restantes = self.intentos_max - self.intentos_usados
        self.info.config(text=f"Intentos restantes: {restantes}")

        if self.intentos_usados >= self.intentos_max:
            self.resultado.config(text=f"😢 Perdiste. El número era {self.numero}")
            self.boton_probar.config(state="disabled")
            self.preguntar_reinicio()

        self.entrada.delete(0, tk.END)

    def preguntar_reinicio(self):
        reiniciar = messagebox.askyesno("Nueva partida", "¿Quieres jugar otra vez?")
        if reiniciar:
            self.reiniciar_partida()

    def reiniciar_partida(self):
        self.info.config(text="Selecciona dificultad para comenzar")
        self.resultado.config(text="")
        self.entrada.delete(0, tk.END)
        self.boton_probar.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoAdivinaNumero(root)
    root.mainloop()
