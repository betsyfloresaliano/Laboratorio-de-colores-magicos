import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import random

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from DATOS.paleta_colores import paleta_colores, orden_colores
from DATOS.combinaciones import combinaciones_magicas

def mezclar_hex(hex1, hex2):
    """Calcula el promedio matemático de dos colores hexadecimales"""
    r1, g1, b1 = int(hex1[1:3], 16), int(hex1[3:5], 16), int(hex1[5:7], 16)
    r2, g2, b2 = int(hex2[1:3], 16), int(hex2[3:5], 16), int(hex2[5:7], 16)
    r, g, b = (r1 + r2) // 2, (g1 + g2) // 2, (b1 + b2) // 2
    return f"#{r:02X}{g:02X}{b:02X}"

def obtener_resultado(color1, color2):
    """Busca la combinación en el diccionario optimizado"""
    if color1 == color2:
        info = paleta_colores[color1]
        return f"¡el mismo color {info['nombre']}!", info["emoji"], info["hex"]
    llave = tuple(sorted([color1, color2]))
    texto, emoji = combinaciones_magicas.get(llave, ("un color misterioso", "🌌"))
    hex_mix = mezclar_hex(paleta_colores[color1]["hex"], paleta_colores[color2]["hex"])
    return texto, emoji, hex_mix

class LaboratorioMagico(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🧙‍♂️ Laboratorio de Alquimia Mágica")
        self.geometry("880x680")
        self.configure(bg="#2b1055")
        self.resizable(False, False)

        self.color1 = None
        self.color2 = None
        self.anim_job = None

        self._construir_encabezado()
        self._construir_selectores()
        self._construir_area_resultado()
        self._construir_botones_accion()
        self._construir_historial()

    def _construir_encabezado(self):
        titulo = tk.Label(
            self, text="✨ Laboratorio de Alquimia Mágica ✨",
            font=("Comic Sans MS", 22, "bold"), bg="#2b1055", fg="#FFD700"
        )
        titulo.pack(pady=(15, 0))
        sub = tk.Label(
            self, text="Elige dos colores y mira la magia suceder 🪄",
            font=("Comic Sans MS", 11), bg="#2b1055", fg="#FFFFFF"
        )
        sub.pack(pady=(0, 10))

    def _construir_selectores(self):
        frame = tk.Frame(self, bg="#2b1055")
        frame.pack(pady=5)

        self.frame_col1 = self._crear_columna_colores(frame, "Color 1", 0, es_col1=True)
        flecha = tk.Label(frame, text="➕", font=("Arial", 28), bg="#2b1055", fg="#FFD700")
        flecha.grid(row=0, column=1, padx=15)
        self.frame_col2 = self._crear_columna_colores(frame, "Color 2", 2, es_col1=False)

    def _crear_columna_colores(self, parent, titulo, columna, es_col1):
        col = tk.Frame(parent, bg="#2b1055")
        col.grid(row=0, column=columna, padx=10)

        tk.Label(col, text=titulo, font=("Comic Sans MS", 12, "bold"),
                 bg="#2b1055", fg="#FFD700").pack(pady=(0, 5))

        grid = tk.Frame(col, bg="#2b1055")
        grid.pack()

        botones = {}
        for i, color in enumerate(orden_colores):
            info = paleta_colores[color]
            fg = "#FFFFFF" if color in ("negro", "morado", "azul", "marron", "rojo") else "#000000"
            btn = tk.Button(
                grid, text=f"{info['emoji']} {info['nombre']}",
                bg=info["hex"], fg=fg, font=("Comic Sans MS", 9, "bold"),
                width=11, relief="raised", bd=3, cursor="hand2",
                command=lambda c=color, es1=es_col1: self._elegir_color(c, es1)
            )
            btn.grid(row=i // 2, column=i % 2, padx=3, pady=3)
            botones[color] = btn

        if es_col1:
            self.botones_col1 = botones
        else:
            self.botones_col2 = botones

        return col

    def _elegir_color(self, color, es_col1):
        if es_col1:
            self.color1 = color
            for c, b in self.botones_col1.items():
                b.config(relief="sunken" if c == color else "raised", bd=5 if c == color else 3)
        else:
            self.color2 = color
            for c, b in self.botones_col2.items():
                b.config(relief="sunken" if c == color else "raised", bd=5 if c == color else 3)

    def _construir_area_resultado(self):
        frame = tk.Frame(self, bg="#1a0a3d", relief="groove", bd=3)
        frame.pack(pady=15, padx=20, fill="x")

        self.canvas = tk.Canvas(frame, width=840, height=90, bg="#1a0a3d", highlightthickness=0)
        self.canvas.pack(pady=10)

        self.swatch1 = self.canvas.create_oval(30, 15, 90, 75, fill="#555555", outline="white", width=2)
        self.texto_mas = self.canvas.create_text(120, 45, text="+", font=("Arial", 22, "bold"), fill="white")
        self.swatch2 = self.canvas.create_oval(150, 15, 210, 75, fill="#555555", outline="white", width=2)
        self.texto_igual = self.canvas.create_text(240, 45, text="=", font=("Arial", 22, "bold"), fill="white")
        self.swatch_resultado = self.canvas.create_oval(270, 5, 350, 85, fill="#333333", outline="#FFD700", width=3)

        self.label_resultado = self.canvas.create_text(
            600, 45, text="Elige dos colores y presiona '¡Mezclar!'",
            font=("Comic Sans MS", 12, "bold"), fill="#FFD700", width=460, justify="center"
        )

    def _construir_botones_accion(self):
        frame = tk.Frame(self, bg="#2b1055")
        frame.pack(pady=5)

        tk.Button(frame, text="🧪 ¡Mezclar!", font=("Comic Sans MS", 11, "bold"),
                  bg="#FFD700", fg="#2b1055", width=14, relief="raised", bd=4,
                  cursor="hand2", command=self._iniciar_mezcla).grid(row=0, column=0, padx=8)

        tk.Button(frame, text="🎲 Sorpresa", font=("Comic Sans MS", 11, "bold"),
                  bg="#FF6FB5", fg="white", width=14, relief="raised", bd=4,
                  cursor="hand2", command=self._mezcla_sorpresa).grid(row=0, column=1, padx=8)

        tk.Button(frame, text="📖 Catálogo", font=("Comic Sans MS", 11, "bold"),
                  bg="#1E88E5", fg="white", width=14, relief="raised", bd=4,
                  cursor="hand2", command=self._mostrar_catalogo).grid(row=0, column=2, padx=8)

        tk.Button(frame, text="🧹 Limpiar", font=("Comic Sans MS", 11, "bold"),
                  bg="#795548", fg="white", width=14, relief="raised", bd=4,
                  cursor="hand2", command=self._limpiar_seleccion).grid(row=0, column=3, padx=8)

    def _construir_historial(self):
        frame = tk.Frame(self, bg="#2b1055")
        frame.pack(pady=(10, 5), padx=20, fill="both", expand=True)

        tk.Label(frame, text="📜 Historial de experimentos", font=("Comic Sans MS", 12, "bold"),
                 bg="#2b1055", fg="#FFD700").pack(anchor="w")

        contenedor = tk.Frame(frame)
        contenedor.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(contenedor)
        scrollbar.pack(side="right", fill="y")

        self.lista_historial = tk.Listbox(
            contenedor, font=("Consolas", 10), bg="#1a0a3d", fg="white",
            selectbackground="#FFD700", height=6, yscrollcommand=scrollbar.set,
            relief="flat", highlightthickness=1, highlightbackground="#FFD700"
        )
        self.lista_historial.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.lista_historial.yview)

    def _limpiar_seleccion(self):
        self.color1 = None
        self.color2 = None
        for b in list(self.botones_col1.values()) + list(self.botones_col2.values()):
            b.config(relief="raised", bd=3)
        self.canvas.itemconfig(self.swatch1, fill="#555555")
        self.canvas.itemconfig(self.swatch2, fill="#555555")
        self.canvas.itemconfig(self.swatch_resultado, fill="#333333")
        self.canvas.itemconfig(self.label_resultado, text="Elige dos colores y presiona '¡Mezclar!'")

    def _mezcla_sorpresa(self):
        self.color1 = random.choice(orden_colores)
        self.color2 = random.choice(orden_colores)
        for c, b in self.botones_col1.items():
            b.config(relief="sunken" if c == self.color1 else "raised", bd=5 if c == self.color1 else 3)
        for c, b in self.botones_col2.items():
            b.config(relief="sunken" if c == self.color2 else "raised", bd=5 if c == self.color2 else 3)
        self._iniciar_mezcla()

    def _iniciar_mezcla(self):
        if not self.color1 or not self.color2:
            messagebox.showinfo("¡Falta un color!", "Por favor elige un color en cada columna antes de mezclar ✨")
            return

        self.canvas.itemconfig(self.swatch1, fill=paleta_colores[self.color1]["hex"])
        self.canvas.itemconfig(self.swatch2, fill=paleta_colores[self.color2]["hex"])
        self.canvas.itemconfig(self.swatch_resultado, fill="#333333")

        self._pasos_animacion = [
            "🧪 Dosificando el primer color...",
            "🧪 Dosificando el segundo color...",
            "⚙️ Mezclando componentes en el reactor...",
            "🔮 ¡Análisis completo!"
        ]
        self._paso_actual = 0
        if self.anim_job:
            self.after_cancel(self.anim_job)
        self._animar_mezcla()

    def _animar_mezcla(self):
        if self._paso_actual < len(self._pasos_animacion):
            self.canvas.itemconfig(self.label_resultado, text=self._pasos_animacion[self._paso_actual])
            self._paso_actual += 1
            self.anim_job = self.after(500, self._animar_mezcla)
        else:
            self._revelar_resultado()

    def _revelar_resultado(self):
        texto, emoji, hex_color = obtener_resultado(self.color1, self.color2)
        self.canvas.itemconfig(self.swatch_resultado, fill=hex_color)
        self.canvas.itemconfig(self.label_resultado, text=f"¡Obtuviste {texto}! {emoji}")

        ahora = datetime.datetime.now().strftime("%H:%M:%S")
        n1 = paleta_colores[self.color1]["nombre"]
        n2 = paleta_colores[self.color2]["nombre"]
        registro = f"[{ahora}]  {n1} + {n2}  ➔  {texto} {emoji}"
        
        self.lista_historial.insert(0, registro)
        
        try:
            ruta_salida = os.path.join(os.path.dirname(__file__), "..", "SALIDAS", "historial_mezclas.txt")
            os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
            with open(ruta_salida, "a", encoding="utf-8") as f:
                f.write(registro + "\n")
        except:
            pass

    def _mostrar_catalogo(self):
        ventana = tk.Toplevel(self)
        ventana.title("📖 Catálogo de Combinaciones")
        ventana.geometry("560x500")
        ventana.configure(bg="#1a0a3d")

        tk.Label(ventana, text="📖 Registro de Combinaciones", font=("Comic Sans MS", 14, "bold"),
                 bg="#1a0a3d", fg="#FFD700").pack(pady=10)

        contenedor = tk.Frame(ventana, bg="#1a0a3d")
        contenedor.pack(fill="both", expand=True, padx=10, pady=5)

        scrollbar = tk.Scrollbar(contenedor)
        scrollbar.pack(side="right", fill="y")

        canvas_scroll = tk.Canvas(contenedor, bg="#1a0a3d", highlightthickness=0, yscrollcommand=scrollbar.set)
        canvas_scroll.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=canvas_scroll.yview)

        interior = tk.Frame(canvas_scroll, bg="#1a0a3d")
        canvas_scroll.create_window((0, 0), window=interior, anchor="nw")

        for llave, (texto, emoji) in combinaciones_magicas.items():
            n1 = paleta_colores[llave[0]]["nombre"]
            n2 = paleta_colores[llave[1]]["nombre"]
            hex_mix = mezclar_hex(paleta_colores[llave[0]]["hex"], paleta_colores[llave[1]]["hex"])

            fila = tk.Frame(interior, bg="#1a0a3d")
            fila.pack(fill="x", pady=3, padx=5)

            muestra = tk.Canvas(fila, width=20, height=20, bg="#1a0a3d", highlightthickness=0)
            muestra.create_oval(2, 2, 18, 18, fill=hex_mix, outline="#FFD700")
            muestra.pack(side="left", padx=(5, 8))

            tk.Label(fila, text=f"{n1} + {n2}  ➔  {texto} {emoji}",
                     font=("Comic Sans MS", 9), bg="#1a0a3d", fg="white",
                     anchor="w").pack(side="left", fill="x", expand=True)

        interior.update_idletasks()
        canvas_scroll.config(scrollregion=canvas_scroll.bbox("all"))

if __name__ == "__main__":
    app = LaboratorioMagico()
    app.mainloop()