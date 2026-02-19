import unittest
from numeros import es_positivo, doble_num
#h
class TestNumeros(unittest.TestCase):

    def test_numero_positivo(self):
        self.assertTrue(es_positivo(5))

    def test_numero_negativo(self):
        self.assertFalse(es_positivo(-3))

    def test_doble_positivo(self):
        self.assertEqual(doble(4), 8)

    def test_doble_negativo(self):
        self.assertEqual(doble(-3), -6)

    def test_doble_cero(self):
        self.assertEqual(doble(0), 0)

if __name__ == "__main__":
    unittest.main()
