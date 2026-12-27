import random
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from Feu import Feu

# ---------- Réglages (à modifier ici) ----------
LARGEUR = 700
HAUTEUR = 600
INTERVALLE = 50              # ms entre deux images
MOTS = ["BONNE", "ANNEE", "2027"]
COULEURS = ["red", "yellow", "cyan", "orange", "magenta", "lime", "pink", "white"]
ESPACE_LETTRES = 90          # pixels entre deux lettres d'un mot
HAUTEUR_PREMIERE_LIGNE = 100
ESPACE_LIGNES = 100          # pixels entre deux lignes de mots
DELAI_ENTRE_FEUX = 10        # images d'attente entre deux feux (10 = 0,5 s)
OPACITE_FOND = 0.5           # 0 = invisible, 1 = image d'origine


class Animation:
    def __init__(self):
        self.creer_fenetre()
        self.creer_feux()

    def creer_fenetre(self):
        self.fenetre = tk.Tk()
        self.fenetre.title("Animation Fireworks")
        ttk.Label(self.fenetre, text="Bonne année !").pack(pady=10)
        
        self.canvas = tk.Canvas(self.fenetre, width=LARGEUR, height=HAUTEUR, bg="black")
        self.canvas.pack()
        
        ttk.Button(self.fenetre, text="Quit", command=self.fenetre.destroy).pack(pady=10)
        
        image = Image.open("paysage.jpg").resize((LARGEUR, HAUTEUR)).convert("RGB")
        noir = Image.new("RGB", image.size, "black")
        image = Image.blend(noir, image, OPACITE_FOND)
        self.image = ImageTk.PhotoImage(image)


    def creer_feux(self):
        self.feux = []
        numero = 0
        for ligne, mot in enumerate(MOTS):
            largeur_mot = (len(mot) - 1) * ESPACE_LETTRES
            for colonne, lettre in enumerate(mot):
                x = LARGEUR / 2 - largeur_mot / 2 + colonne * ESPACE_LETTRES
                hauteur = HAUTEUR_PREMIERE_LIGNE + ligne * ESPACE_LIGNES
                couleur = random.choice(COULEURS)
                self.feux.append(Feu(self.canvas, x, couleur, lettre,
                                     hauteur, numero * DELAI_ENTRE_FEUX, HAUTEUR))
                numero += 1

    def dessiner_fond(self):
        self.canvas.create_image(0, 0, image=self.image, anchor="nw")
        

    def resetCanvas(self):
        self.canvas.delete("all")

    def animer(self):
        self.resetCanvas()
        self.dessiner_fond()
        for feu in self.feux:
            feu.avancer()
        self.feux = [feu for feu in self.feux if not feu.est_termine()]
        self.fenetre.after(INTERVALLE, self.animer)

    def lancer(self):
        self.animer()
        self.fenetre.mainloop()

        


if __name__ == "__main__":
    Animation().lancer()