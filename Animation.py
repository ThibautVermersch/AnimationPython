import tkinter as tk
from tkinter import ttk
import math
from Feu import Feu


class Animation:
    def __init__(self):
        self.fenetre = tk.Tk()
        self.fenetre.title("Animation Fireworks")
        self.fenetre.geometry("700x700")

        ttk.Label(self.fenetre, text="Début de l'animation").pack(pady=10)

        self.canvas = tk.Canvas(self.fenetre, width=700, height=700, bg="black")
        self.canvas.pack()

        ttk.Button(self.fenetre, text="Quit", command=self.fenetre.destroy).pack()

        self.feux = [
            Feu(self.canvas, 150, "red"),
            Feu(self.canvas, 350, "yellow"),
        ]


    def resetCanvas(self):
        self.canvas.delete("all")

    
    def animer(self):
        self.resetCanvas()
        for feu in self.feux:
            feu.avancer()
        self.feux = [feu for feu in self.feux if not feu.est_termine()]
        self.fenetre.after(50, self.animer)
        

    def lancer(self):
        self.animer()
        self.fenetre.mainloop()


if __name__ == "__main__":
    Animation().lancer()