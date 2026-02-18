import unittest
from calculadoraa import suma, resta, division

class Testcalculadora(unittest.TestCase):
    def setup(self):
        print('INICIANDO PRUEBA...⌛')
    def tearDown(self):
        print("Prueba finalizada👍.")

    def test_suma(self):
        self.assertEqual(suma(2, 3), 5)

    def test_resta(self):
        self.assertEqual(resta(5, 3), 2)

    def test_division(self):
        self.assertEqual(division(10, 2), 5)

    def test_division_cero(self):
        self.assertEqual(division(10, 0),0)

if __name__ == "__main__":
    unittest.main()

