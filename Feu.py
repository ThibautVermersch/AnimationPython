import math
from Lettre import Lettre
class Feu:
    def __init__(self, canvas, x, couleur, caractere, hauteur, delai, y_depart):
        self.canvas = canvas
        self.x = x
        self.y = y_depart
        self.rayon = 0
        self.couleur = couleur
        self.caractere = caractere
        self.lettre = None   # pas encore créée
        self.duree = 0       # images écoulées depuis l'apparition
        self.hauteur = hauteur    # y où le feu explose
        self.delai = delai        # images à attendre avant de partir

    def avancer(self):
        if self.delai > 0:
            self.delai -= 1
            return              # on sort : rien à faire pour l'instant

        if self.y >self.hauteur:
            self.y-=5
            self.canvas.create_text(self.x, self.y, text="*", fill=self.couleur)
        elif self.rayon < 60:
            self.rayon += 10
            for i in range(8):
                angle = i * 2 * math.pi / 8
                x = self.x + self.rayon * math.cos(angle)
                y = self.y + self.rayon * math.sin(angle)
                self.canvas.create_text(x, y, text="*", fill=self.couleur)
        else :
            if self.lettre is None:
                self.lettre = Lettre(self.canvas, self.caractere, self.x - 24, self.y - 24, self.couleur)
            self.lettre.dessiner()
            self.duree += 1

    def est_termine(self):
        return self.duree >=250