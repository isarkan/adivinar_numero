import customtkinter as ctk
from tkinter import messagebox
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class JuegoAdivinaNumero:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Adivina el Número PRO")
        self.root.geometry("620x500")
        self.root.resizable(False, False)

        self.numero = 0
        self.intentos_max = 0
        self.intentos_usados = 0
        self.puntaje_total = 0
        self.puntaje_partida = 0

        self.crear_interfaz()

    def crear_interfaz(self):
        self.titulo = ctk.CTkLabel(self.root, text="🎯 Adivina el Número", font=("Arial", 28, "bold"))
        self.titulo.pack(pady=20)

        self.info = ctk.CTkLabel(self.root, text="Selecciona una dificultad", font=("Arial", 16))
        self.info.pack(pady=10)

        frame = ctk.CTkFrame(self.root)
        frame.pack(pady=15)

        ctk.CTkButton(frame, text="Fácil", width=120, command=lambda: self.iniciar_juego(10)).grid(row=0, column=0, padx=10, pady=10)
        ctk.CTkButton(frame, text="Medio", width=120, command=lambda: self.iniciar_juego(5)).grid(row=0, column=1, padx=10, pady=10)
        ctk.CTkButton(frame, text="Difícil", width=120, command=lambda: self.iniciar_juego(3)).grid(row=0, column=2, padx=10, pady=10)

        self.entrada = ctk.CTkEntry(self.root, placeholder_text="Escribe un número del 1 al 100", width=300, height=45, justify="center")
        self.entrada.pack(pady=20)

        self.boton_probar = ctk.CTkButton(self.root, text="🎲 Probar número", state="disabled", command=self.verificar)
        self.boton_probar.pack(pady=10)

        self.resultado = ctk.CTkLabel(self.root, text="", font=("Arial", 18))
        self.resultado.pack(pady=15)

        self.progress = ctk.CTkProgressBar(self.root, width=400)
        self.progress.pack(pady=10)
        self.progress.set(0)

        self.score = ctk.CTkLabel(self.root, text="🏆 Puntaje total: 0", font=("Arial", 18, "bold"))
        self.score.pack(pady=20)

        self.btn_reiniciar = ctk.CTkButton(self.root, text="🔄 Reiniciar", command=self.reiniciar_partida)
        self.btn_reiniciar.pack(pady=10)

    def iniciar_juego(self, intentos):
        self.numero = random.randint(1, 100)
        self.intentos_max = intentos
        self.intentos_usados = 0
        self.puntaje_partida = intentos * 10
        self.progress.set(0)
        self.info.configure(text=f"Intentos disponibles: {intentos}")
        self.resultado.configure(text="🎮 Juego iniciado")
        self.entrada.delete(0, "end")
        self.boton_probar.configure(state="normal")

    def verificar(self):
        valor = self.entrada.get().strip()
        if not valor.isdigit():
            messagebox.showwarning("Dato inválido", "Ingresa un número válido")
            return

        intento = int(valor)
        self.intentos_usados += 1
        progreso = self.intentos_usados / self.intentos_max
        self.progress.set(progreso)

        if intento == self.numero:
            self.puntaje_total += self.puntaje_partida
            self.resultado.configure(text=f"🎉 ¡Correcto! Era {self.numero}")
            self.score.configure(text=f"🏆 Puntaje total: {self.puntaje_total}")
            self.boton_probar.configure(state="disabled")
            self.preguntar_reinicio()
            return

        elif intento < self.numero:
            self.resultado.configure(text="⬆️ El número es mayor")
        else:
            self.resultado.configure(text="⬇️ El número es menor")

        self.puntaje_partida -= 10
        restantes = self.intentos_max - self.intentos_usados
        self.info.configure(text=f"Intentos restantes: {restantes}")

        if self.intentos_usados >= self.intentos_max:
            self.resultado.configure(text=f"😢 Perdiste. Era {self.numero}")
            self.boton_probar.configure(state="disabled")
            self.preguntar_reinicio()

        self.entrada.delete(0, "end")

    def preguntar_reinicio(self):
        if messagebox.askyesno("Nueva partida", "¿Quieres volver a jugar?"):
            self.reiniciar_partida()

    def reiniciar_partida(self):
        self.info.configure(text="Selecciona una dificultad")
        self.resultado.configure(text="")
        self.entrada.delete(0, "end")
        self.progress.set(0)
        self.boton_probar.configure(state="disabled")


if __name__ == "__main__":
    root = ctk.CTk()
    app = JuegoAdivinaNumero(root)
    root.mainloop()
