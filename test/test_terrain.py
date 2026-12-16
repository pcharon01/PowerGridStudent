
import unittest
import xmlrunner

from Terrain import Terrain, Case

class TestTerrain(unittest.TestCase):

    def test_chargement(self):
        t1 = [
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.ENTREE, Case.VIDE, Case.VIDE, Case.VIDE, ]
            ]
        
        t2 = [
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.CLIENT, ], 
                [Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.ENTREE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, ], 
                [Case.VIDE, Case.VIDE, Case.VIDE, Case.CLIENT, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.OBSTACLE, Case.VIDE, Case.VIDE, Case.VIDE, Case.VIDE, ]
            ]

        t = Terrain()

        t.charger("terrains/t1.txt")

        self.assertNotEqual(len(t.cases), 0)

        for l in range(10):
            for c in range(10):
                self.assertEqual(t.cases[l][c], t1[l][c])

        t = Terrain()

        t.charger("terrains/t2.txt")

        self.assertNotEqual(len(t.cases), 0)

        for l in range(10):
            for c in range(10):
                self.assertEqual(t.cases[l][c], t2[l][c])

    def test_get_entree(self):
        t = Terrain()
        t.cases = [
                [Case.VIDE, Case.VIDE, Case.ENTREE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        entree = t.get_entree()
        self.assertIsNotNone(entree)
        self.assertEqual(entree[0], 0)
        self.assertEqual(entree[1], 2)

    def test_accesseur(self):
        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.OBSTACLE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        self.assertEqual(t[0][0], Case.ENTREE)
        self.assertEqual(t[0][1], Case.VIDE)
        self.assertEqual(t[1][2], Case.CLIENT)
        self.assertEqual(t[0][2], Case.OBSTACLE)

    def test_afficher(self):
        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.OBSTACLE ],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        t.afficher()

if __name__ == "__main__":
    unittest.main(testRunner=xmlrunner.XMLTestRunner(output="test-reports"))

