import unittest
from main import *

class Exercises(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(factorial(5), 120)
        self.assertTrue(is_prime(17))
        self.assertFalse(is_prime(1))
        self.assertEqual(fibonacci(5), [0,1,1,2,3])
        self.assertEqual(gcd(24,36),12)
    def test_text(self):
        self.assertTrue(palindrome('Never odd or even'))
        self.assertEqual(word_counts('a A b'), {'a':2,'b':1})
    def test_search(self):
        self.assertEqual(binary_search([1,3,5],3),1)
        self.assertEqual(binary_search([],3),-1)
