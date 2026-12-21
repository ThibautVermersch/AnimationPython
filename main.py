import time
import random
import os

os.system("")  # active les couleurs ANSI sur certains terminaux Windows

VERT = "\033[92m"
RESET = "\033[0m"
COULEURS_BOULES = ["\033[91m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"]

for layer in range(3):
    for i in range(layer + 1, layer + 5):
        largeur = 2 * i - 1                       # nombre de caractères sur la ligne
        position_boule = random.randrange(largeur) # une position au hasard entre 0 et largeur-1

        ligne = ""
        for pos in range(largeur):
            if pos == position_boule:
                ligne += random.choice(COULEURS_BOULES) + "o"   # la boule colorée
            else:
                ligne += VERT + "x"                              # le reste en vert

        print(" " * (6 - i) + ligne + RESET)
        time.sleep(0.1)
        
for i in range(2):
    print(" "*4 + ("\033[38;2;139;69;19m" + "|||" + "\033[0m"))


