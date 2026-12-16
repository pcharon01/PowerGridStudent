
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        entree = t.get_entree()
        if entree == (-1, -1):
            return -1, {}, []

        hauteur = t.hauteur if t.hauteur else len(t.cases)

        def accessible(coordonnees: tuple[int, int]) -> bool:
            ligne, colonne = coordonnees
            return (
                0 <= ligne < hauteur
                and 0 <= colonne < len(t.cases[ligne])
                and t.cases[ligne][colonne] != Case.OBSTACLE
            )

        sommets: set[tuple[int, int]] = set()

        if not accessible(entree):
            return -1, {}, []

        sommets.add(entree)
        chemins: list[list[tuple[int, int]]] = []

        for cible in t.get_clients():
            if not accessible(cible):
                continue

            file = [entree]
            parents: dict[tuple[int, int], tuple[int, int] | None] = {
                entree: None
            }
            position = 0
            while position < len(file) and cible not in parents:
                ligne, colonne = file[position]
                position += 1
                for voisin in (
                    (ligne - 1, colonne),
                    (ligne, colonne - 1),
                    (ligne, colonne + 1),
                    (ligne + 1, colonne),
                ):
                    if accessible(voisin) and voisin not in parents:
                        parents[voisin] = (ligne, colonne)
                        file.append(voisin)

            if cible not in parents:
                continue

            chemin = []
            courant = cible
            while courant is not None:
                sommets.add(courant)
                chemin.append(courant)
                courant = parents[courant]

            chemin.reverse()
            chemins.append(chemin)

        noeud_entree = 0
        noeuds: dict[int, tuple[int, int]] = {}
        ids: dict[tuple[int, int], int] = {}

        ids[entree] = noeud_entree
        noeuds[noeud_entree] = entree
        prochain_id = 1
        for coordonnees in sorted(sommets):
            if coordonnees not in ids:
                ids[coordonnees] = prochain_id
                noeuds[prochain_id] = coordonnees
                prochain_id += 1

        arcs: list[tuple[int, int]] = []
        for chemin in chemins:
            for courant, suivant in zip(chemin, chemin[1:]):
                arc = (
                    min(ids[courant], ids[suivant]),
                    max(ids[courant], ids[suivant]),
                )
                if arc not in arcs:
                    arcs.append(arc)

        return noeud_entree, noeuds, arcs

