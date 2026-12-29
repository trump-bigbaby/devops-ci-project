import unittest
from app import multiply


class TestMultiplication(unittest.TestCase):

    def test_multiply(self):
        self.assertEqual(multiply(4, 5), 20)
