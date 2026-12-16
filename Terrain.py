
from enum import Enum

class Case(Enum):
    VIDE = 0
    OBSTACLE = 1
    CLIENT = 2
    ENTREE = 4

class Terrain:
    def __init__(self):
        self.largeur = 0
        self.hauteur = 0
        self.cases = []

    def charger(self, fichier):
        self.cases.clear()

        with open(fichier, "r") as f:
            for ligne in f:
                ligne = ligne[:-1]

                ligne_terrain = list()

                for c in ligne:
                    if c == "E":
                        ligne_terrain.append(Case.ENTREE)
                    elif c == "C":
                        ligne_terrain.append(Case.CLIENT)
                    elif c == " ":
                        ligne_terrain.append(Case.OBSTACLE)
                    elif c == "~":
                        ligne_terrain.append(Case.VIDE)
                    else:
                        print(f"Terrain invalide: '{c}'")

                self.cases.append(ligne_terrain)
                self.largeur = len(ligne_terrain)

            self.hauteur = len(self.cases)

    def __getitem__(self, l):
        return self.cases[l]

    def get_clients(self) -> list[tuple[int, int]]:
        clients = []
        for i, l in enumerate(self.cases):
            for j, c in enumerate(l):
                if c == Case.CLIENT:
                    clients.append((i, j))
        return clients

    def get_entree(self) -> tuple[int, int]:
        for i, l in enumerate(self.cases):
            for j, c in enumerate(l):
                if c == Case.ENTREE:
                    return (i, j)
        return (-1, -1)

    def afficher(self):
        for l in self.cases:
            for c in l:
                if c == Case.OBSTACLE:
                    print("X", end="")
                if c == Case.CLIENT:
                    print("C", end="")
                if c == Case.VIDE:
                    print("~", end="")
                if c == Case.ENTREE:
                    print("E", end="")
                else:
                    print(" ", end="")
            print()
