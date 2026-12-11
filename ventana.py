import tkinter as tk
from saludo import bienvenida
modulo = {"bienvenida": bienvenida}
class app(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("nombre generico que nose que poner xd")
        
        self.geometry("1250x720")
        self.conten = tk.Frame(self, bg="white")
        self.conten.pack(fill="both", expand=True)
        self.conten.grid_rowconfigure(0, weight=1)
        self.conten.grid_columnconfigure (0, weight=1)
        tk.Label(self.conten,
                 text="se supone que no deberias ver esto",
                 font=("Arial", 32)).pack(side="top")
        
        self.pant = {}
        self.crear("bienvenida", bienvenida)
        self.mostrar("bienvenida")
        
    def crear(self, nombre, clase):
        frame = clase(self.conten, self)
        frame.grid(row=0, column=0, sticky="nsew")
        self.pant [nombre] = frame
        
    def mostrar(self, nombre):
        frame = self.pant[nombre] 
        
if __name__ == "__main__":
    app().mainloop()