import tkinter as tk 
class bienvenida(tk.Frame):
    def __init__(self, padre, controlador):
        super().__init__(padre, bg="white")
        self.controlador = controlador
        tk.Button(self, text="← Menú principal",
            command=lambda: controlador.mostrar("Principal")).grid()