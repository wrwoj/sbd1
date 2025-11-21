import unittest
from encoding import encode_float64_to_base64, decode_float64_from_base64

class TestFloat64Encoding(unittest.TestCase):
    def test_if_number_is_the_same_after_encode_decode(self):
        original_value = 123.456
        encoded = encode_float64_to_base64(original_value)
        decoded = decode_float64_from_base64(encoded)
        self.assertAlmostEqual(original_value, decoded, places=15)

    def test_zero(self):
        self.assertEqual(decode_float64_from_base64(encode_float64_to_base64(0.0)), 0.0)

    def test_negative(self):
        value = -9876.54321
        self.assertAlmostEqual(decode_float64_from_base64(encode_float64_to_base64(value)), value, places=15)

if __name__ == '__main__':
    unittest.main()
