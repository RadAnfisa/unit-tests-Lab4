import unittest
from rectangle import area, perimeter 

class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = area(10, 0)
        self.assertEqual(res, 0)
      
    def test_square_mul(self):
        res = area(10, 10)
        self.assertEqual(res, 100)
      
    def test_integer_mul(self):
        self.assertEqual(area(3, 4), 12)

    def test_float_mul(self):
        self.assertAlmostEqual(area(2.5, 2.0), 5.0, places=2)

    def test_negative_area_sides(self):
        with self.assertRaises(ValueError):
            area(-2, 8)
        with self.assertRaises(ValueError):
            area(8, -2)
            

    def test_zero_side_perimeter(self):
        self.assertEqual(perimeter(0, 5), 10)

    def test_square_sides_perimeter(self):
        res = perimeter(5, 5)
        self.assertEqual(res, 20)

    def test_integer_perimeter(self):
        self.assertEqual(perimeter(3, 4), 14)

    def test_float_perimeter(self):
        self.assertAlmostEqual(perimeter(1.5, 3.0), 9.0, places=2)
        
    def test_negative_perimeter_sides(self):
        with self.assertRaises(ValueError):
            perimeter(-3, 5)
        with self.assertRaises(ValueError):
            perimeter(8, -2)

if __name__ == '__main__':
    unittest.main()