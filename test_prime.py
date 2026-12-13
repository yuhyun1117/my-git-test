import unittest

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

class TestPrime(unittest.TestCase):

    def test_prime(self):
        self.assertTrue(is_prime(7))

    def test_not_prime(self):
        self.assertFalse(is_prime(4))

    def test_one(self):
        self.assertFalse(is_prime(1))

if __name__ == "__main__":
    unittest.main()
