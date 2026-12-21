import math
class Feu:
    def __init__(self, canvas, x, couleur):
        self.canvas = canvas    # le ciel où dessiner
        self.x = x              # position horizontale
        self.y = 680            # départ en bas
        self.rayon = 0          # taille de l'explosion
        self.couleur = couleur

    def avancer(self):
        if self.y >100:
            self.y-=5
            self.canvas.create_text(self.x, self.y, text="*", fill=self.couleur)
        elif self.rayon < 60:
            self.rayon += 10
            for i in range(8):
                angle = i * 2 * math.pi / 8
                x = self.x + self.rayon * math.cos(angle)
                y = self.y + self.rayon * math.sin(angle)
                self.canvas.create_text(x, y, text="*", fill=self.couleur)

    def est_termine(self):
        return self.y<=100 and self.rayon>=60