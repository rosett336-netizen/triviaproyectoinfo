import random
import tkinter as tk
from tkinter import messagebox

categorias = {
    "Matemáticas": [
        {
            "pregunta": "¿Cuánto es 15 × 6?",
            "opciones": ["A) 80", "B) 90", "C) 95", "D) 100"],
            "respuesta": "B"
        },
        {
            "pregunta": "¿Cuál es la raíz cuadrada de 144?",
            "opciones": ["A) 12", "B) 14", "C) 16", "D) 18"],
            "respuesta": "A"
        },
        {
            "pregunta": "¿Cuanto es 200 + 12?",
            "opciones": ["A) 125", "B)212", "C) 220", "D) 250"],
            "respuesta": "B"
        },
        {
            "pregunta": "¿Cual de los siguientes es un numero entero?",
            "opciones": ["A) 2.0", "B) 23.4", "C) 0.1", "D) 12"],
            "respuesta": "D"
        },
        {
            "pregunta": "¿Cual de los siguiente no es un numero entero?",
            "opciones": ["A) 125", "B)212", "C) 22.0", "D) 250"],
            "respuesta": "B"

        },
    ],
    "Cultura General": [
        {
            "pregunta": "¿Cuál es el país más grande del mundo?",
            "opciones": ["A) China", "B) Estados Unidos", "C) Rusia", "D) Canadá"],
            "respuesta": "C"
        },
        {
            "pregunta": "¿Cuántos continentes existen?",
            "opciones": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "respuesta": "B"
        },
        {   "pregunta": "¿Cual es la capital de Alemania?",
            "opciones": ["A) moscú", "B) Quito", "C)  Seoúl", "D) Berlín"],
            "respuesta": "D"
        },
        {   "pregunta": "¿En que año fue la Segunda guerra mundial?",
            "opciones": ["A) 1939", "B) 1928", "C)  1950", "D) 1990"],
            "respuesta": "A"
        },
        {   "pregunta": "¿Cuantos huesos tiene el cuerpo humano adulto?",
            "opciones": ["A) 206", "B) 300", "C)  150", "D) 210"],
            "respuesta": "A"
        },   
    
    ],
    "Música": [
        {
            "pregunta": "¿Cuántas notas musicales básicas existen?",
            "opciones": ["A) 5", "B) 7", "C) 8", "D) 10"],
            "respuesta": "B"
        },
        {
            "pregunta": "¿Qué instrumento tiene teclas blancas y negras?",
            "opciones": ["A) Violín", "B) Guitarra", "C) Piano", "D) Trompeta"],
            "respuesta": "C"
        },
         {
            "pregunta": "¿Quien canta titi me pregunto?",
            "opciones": ["A) Bad bunny", "B) Rauw Alejandro", "C) BTS", "D) Romeo Santos"],
            "respuesta": "A"
        },
         {
            "pregunta": "¿Quien es el Rey del Pop?",
            "opciones": ["A) El Faraon Love shady", "B) The Weekend", "C) Michael Jackson", "D) Justin Bieber"],
            "respuesta": "C"
        },
         {
            "pregunta": "¿Que cantante murio por un accidente de avión el 9/12/2012?",
            "opciones": ["A) Selena Quintanilla", "B) Oliver Tree", "C) Cancerbero", "D) Jenni Rivera"],
            "respuesta": "D"
        },
    ],
    "Películas": [
        {
            "pregunta": "¿Cómo se llama el muñeco vaquero de Toy Story?",
            "opciones": ["A) Woody", "B) Buzz", "C) Andy", "D) Rex"],
            "respuesta": "A"
        },
        {
            "pregunta": "¿Qué película tiene el personaje Jack Sparrow?",
            "opciones": [
                "A) Harry Potter",
                "B) Piratas del Caribe",
                "C) Titanic",
                "D) Avatar"
            ],
            "respuesta": "B"
        },
         {
            "pregunta": "¿Como se llama la saga de peliculas de vampiros y hombres lobos?",
            "opciones": [
                "A) Diario de Vampiros",
                "B) Crepusculo",
                "C) Decendientes 2",
                "D) Stranger Things"
            ],
            "respuesta": "B"
        },

        {
            "pregunta": "¿En que pelicula aparece el personaje GhostFace?",
            "opciones": [
                "A) Viernes 13",
                "B) Scream",
                "C) El Conjuro",
                "D) La noche del demonio"
            ],
            "respuesta": "B"
        },
        {
            "pregunta": "¿Como se llama el personaje principal de la pelicula A todos los chicos que me enamore?",
            "opciones": [
                "A) Bella Swang",
                "B) Serena",
                "C) Bellie",
                "D) Lara jean"
            ],
            "respuesta": "D"
        },
 
    ]
 }
         
 
class TriviaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Trivia Python")
        self.root.geometry("1080x1080")
        self.root.resizable(False, False)

        self.puntaje = 0
        self.categoria_actual = None
        self.preguntas = []
        self.indice_pregunta = 0
        self.respuesta_seleccionada = tk.StringVar()

        self.crear_interfaz()
        self.mostrar_pantalla_categorias()

    def crear_interfaz(self):
        self.colores_arcoiris = ["#FF4B4B", "#FFAD33", "#FFF14A", "#66CC66", "#4B78FF", "#8A4BFF"]
        self.root.config(bg="#FFF5E6")

        self.titulo = tk.Label(self.root, text="Trivia Python", font=("Arial", 20, "bold"), bg="#FF4B4B", fg="white", padx=10, pady=8)
        self.titulo.pack(pady=10, fill="x")

        self.frame_contenido = tk.Frame(self.root, bg="#FFF5E6")
        self.frame_contenido.pack(fill="both", expand=True)

        self.frame_categoria = tk.Frame(self.frame_contenido, bg="#FFF5E6")
        self.frame_pregunta = tk.Frame(self.frame_contenido, bg="#FFF5E6")

        self.categoria_label = tk.Label(self.frame_categoria, text="Elige una categoría:", font=("Arial", 14), bg="#FFF5E6")
        self.categoria_label.pack(pady=10)

        self.botones_categoria = []
        for i, nombre in enumerate(categorias.keys()):
            color = self.colores_arcoiris[i % len(self.colores_arcoiris)]
            boton = tk.Button(self.frame_categoria, text=nombre, width=20, font=("Arial", 12), bg=color, fg="white", activebackground="#FFFFFF", activeforeground="black", command=lambda n=nombre: self.seleccionar_categoria(n))
            boton.pack(pady=5)
            self.botones_categoria.append(boton)

        self.salir_boton = tk.Button(self.frame_categoria, text="Salir", width=20, font=("Arial", 12), bg="#888888", fg="white", activebackground="#AAAAAA", command=self.root.quit)
        self.salir_boton.pack(pady=15)

        self.pregunta_label = tk.Label(self.frame_pregunta, text="", wraplength=480, justify="left", font=("Arial", 14), bg="#FFF5E6")
        self.pregunta_label.pack(pady=15)

        self.opciones_frame = tk.Frame(self.frame_pregunta, bg="#FFF5E6")
        self.opciones_frame.pack(pady=10)

        self.radio_opciones = []
        for valor in ["A", "B", "C", "D"]:
            radio = tk.Radiobutton(self.opciones_frame, text="", variable=self.respuesta_seleccionada, value=valor, font=("Arial", 12), anchor="w", justify="left", bg="#FFF5E6", activebackground="#FFF5E6")
            radio.pack(fill="x", padx=20, pady=2)
            self.radio_opciones.append(radio)

        self.resultado_label = tk.Label(self.frame_pregunta, text="", font=("Arial", 12, "bold"), bg="#FFF5E6")
        self.resultado_label.pack(pady=10)

        self.boton_siguiente = tk.Button(self.frame_pregunta, text="Responder", width=16, font=("Arial", 12), bg="#4B78FF", fg="white", activebackground="#6F92FF", command=self.responder_pregunta)
        self.boton_siguiente.pack(side="left", padx=20, pady=10)

        self.boton_volver = tk.Button(self.frame_pregunta, text="Volver al menú", width=16, font=("Arial", 12), bg="#8A4BFF", fg="white", activebackground="#A368FF", command=self.mostrar_pantalla_categorias)
        self.boton_volver.pack(side="right", padx=20, pady=10)

        self.puntaje_label = tk.Label(self.root, text="Puntaje: 0", font=("Arial", 12), bg="#FFF5E6")
        self.puntaje_label.pack(pady=5)

    def mostrar_pantalla_categorias(self):
        self.frame_pregunta.pack_forget()
        self.frame_categoria.pack(fill="both", expand=True)
        self.puntaje_label.config(text=f"Puntaje: {self.puntaje}")
        self.respuesta_seleccionada.set("")
        self.resultado_label.config(text="")

    def seleccionar_categoria(self, nombre_categoria):
        self.categoria_actual = nombre_categoria
        self.preguntas = categorias[nombre_categoria][:]
        random.shuffle(self.preguntas)
        self.indice_pregunta = 0
        self.frame_categoria.pack_forget()
        self.frame_pregunta.pack(fill="both", expand=True)
        self.mostrar_pregunta()

    def mostrar_pregunta(self):
        if self.indice_pregunta >= len(self.preguntas):
            self.mostrar_resultado_final()
            return

        pregunta = self.preguntas[self.indice_pregunta]
        self.pregunta_label.config(text=f"{pregunta['pregunta']}")

        for i, opcion_texto in enumerate(pregunta["opciones"]):
            self.radio_opciones[i].config(text=opcion_texto)

        self.respuesta_seleccionada.set("")
        self.resultado_label.config(text="")
        self.boton_siguiente.config(text="Responder")

    def responder_pregunta(self):
        respuesta = self.respuesta_seleccionada.get()
        if not respuesta:
            messagebox.showwarning("Advertencia", "Selecciona una opción antes de continuar.")
            return

        pregunta = self.preguntas[self.indice_pregunta]
        if respuesta == pregunta["respuesta"]:
            self.puntaje += 10
            self.resultado_label.config(text="✅ ¡Correcto!", fg="green")
        else:
            self.resultado_label.config(text=f"❌ Incorrecto. Respuesta correcta: {pregunta['respuesta']}", fg="red")

        self.puntaje_label.config(text=f"Puntaje: {self.puntaje}")
        self.boton_siguiente.config(text="Siguiente")
        self.boton_siguiente.config(command=self.siguiente_pregunta)

    def siguiente_pregunta(self):
        self.indice_pregunta += 1
        if self.indice_pregunta < len(self.preguntas):
            self.boton_siguiente.config(command=self.responder_pregunta)
            self.mostrar_pregunta()
        else:
            self.mostrar_resultado_final()

    def mostrar_resultado_final(self):
        mensaje = f"Has terminado la categoría {self.categoria_actual}.\nPuntaje actual: {self.puntaje}."
        if self.puntaje >= 30:
            mensaje += "\n🌟 ¡Excelente!"
        elif self.puntaje >= 10:
            mensaje += "\n👍 Buen trabajo"
        else:
            mensaje += "\n😄 Sigue practicando"

        messagebox.showinfo("Resultado final", mensaje)
        self.mostrar_pantalla_categorias()


if __name__ == "__main__":
    root = tk.Tk()
    app = TriviaApp(root)
    root.mainloop()
