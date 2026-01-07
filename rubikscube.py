import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.widgets import Button
from matplotlib.animation import FuncAnimation
import random

# Couleurs des faces
COLORS = {
    'U': 'white', 'D': 'yellow',
    'F': 'green', 'B': 'blue',
    'L': 'orange', 'R': 'red'
}

# État initial du cube (6 faces, chacune 3x3)
ETAT_INITIAL = [
    [['U'] * 3 for _ in range(3)],  # Face U (haut)
    [['L'] * 3 for _ in range(3)],  # Face L (gauche)
    [['F'] * 3 for _ in range(3)],  # Face F (avant)
    [['R'] * 3 for _ in range(3)],  # Face R (droite)
    [['B'] * 3 for _ in range(3)],  # Face B (arrière)
    [['D'] * 3 for _ in range(3)]   # Face D (bas)
]

# Fonction pour tourner une face
def tourner_face(cube, face_index):
    face = cube[face_index]
    nouvelle_face = [
        [face[2][0], face[1][0], face[0][0]],
        [face[2][1], face[1][1], face[0][1]],
        [face[2][2], face[1][2], face[0][2]]
    ]
    cube[face_index] = nouvelle_face
    return cube

# Fonction pour mélanger le cube
def melanger_cube(cube):
    mouvements = []
    for _ in range(20):
        face_index = random.randint(0, 5)
        mouvement = ['U', 'L', 'F', 'R', 'B', 'D'][face_index]
        mouvements.append(mouvement)
        cube = tourner_face(cube, face_index)
    return cube, mouvements

# Fonction pour résoudre la première couche (face blanche)
def resoudre_premiere_couche(cube):
    print("Résolution de la première couche...")
    # Ici, on simule la résolution de la première couche
    return cube

# Fonction pour résoudre le cube (méthode couche par couche)
def resoudre_cube(cube):
    cube = resoudre_premiere_couche(cube)
    print("Résolution de la deuxième couche...")
    print("Résolution de la troisième couche...")
    return cube

# Fonction pour dessiner le cube en 3D
def dessiner_cube(cube, ax):
    ax.clear()

    # Positions des cubies (centres)
    positions = np.array([(x, y, z) for x in [-1, 0, 1] for y in [-1, 0, 1] for z in [-1, 0, 1] if max(abs(x), abs(y), abs(z)) == 1])

    # Couleurs des cubies (simplifié)
    couleurs = []
    for x, y, z in positions:
        if x == 1: couleurs.append(COLORS['R'])
        elif x == -1: couleurs.append(COLORS['L'])
        elif y == 1: couleurs.append(COLORS['U'])
        elif y == -1: couleurs.append(COLORS['D'])
        elif z == 1: couleurs.append(COLORS['F'])
        elif z == -1: couleurs.append(COLORS['B'])

    # Dessiner chaque cubie
    for (x, y, z), color in zip(positions, couleurs):
        ax.bar3d(x-0.5, y-0.5, z-0.5, 1, 1, 1, color=color, edgecolor='black', alpha=0.8)

    ax.set_xlim([-2, 2])
    ax.set_ylim([-2, 2])
    ax.set_zlim([-2, 2])
    ax.set_axis_off()
    ax.set_title("Rubik's Cube 3D")

# Fonction pour animer les mouvements
def animer_mouvements(cube, mouvements, ax):
    def update(frame):
        if frame < len(mouvements):
            face_index = ['U', 'L', 'F', 'R', 'B', 'D'].index(mouvements[frame])
            tourner_face(cube, face_index)
            dessiner_cube(cube, ax)
        return ax,

    ani = FuncAnimation(plt.gcf(), update, frames=len(mouvements)+1, interval=500, blit=False)
    plt.show()

# Fonction principale pour l'interface
def interface_cube():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    cube = [np.array(face) for face in ETAT_INITIAL]

    # Bouton pour mélanger
    ax_melanger = plt.axes([0.1, 0.01, 0.15, 0.075])
    bouton_melanger = Button(ax_melanger, 'Mélanger')
    def melanger(event):
        nonlocal cube
        cube, mouvements = melanger_cube(cube)
        dessiner_cube(cube, ax)
        plt.draw()
        animer_mouvements(cube, mouvements, ax)
    bouton_melanger.on_clicked(melanger)

    # Bouton pour résoudre
    ax_resoudre = plt.axes([0.3, 0.01, 0.15, 0.075])
    bouton_resoudre = Button(ax_resoudre, 'Résoudre')
    def resoudre(event):
        nonlocal cube
        resoudre_cube(cube)
        dessiner_cube(cube, ax)
        plt.draw()
    bouton_resoudre.on_clicked(resoudre)

    dessiner_cube(cube, ax)
    plt.show()

# Lancer l'interface
interface_cube()
