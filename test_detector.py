
import unittest

from detector import analyse_url


class TestPhishingDetector(unittest.TestCase):

    def test_safe_example(self):
        result = analyse_url("https://www.google.com")

        self.assertTrue(result["valid"])
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["risk"], "Low Risk")

    def test_http_website(self):
        result = analyse_url("http://example.com")

        self.assertTrue(result["valid"])
        self.assertEqual(result["score"], 15)

    def test_suspicious_domain(self):
        result = analyse_url(
            "http://secure-bank-login-example.com"
        )

        self.assertEqual(result["risk"], "High Risk")
        self.assertEqual(result["score"], 50)

    def test_ip_address(self):
        result = analyse_url("http://192.168.1.1/login")

        self.assertTrue(result["valid"])
        self.assertEqual(result["score"], 45)

    def test_url_shortener(self):
        result = analyse_url("https://bit.ly/example")

        self.assertTrue(result["valid"])
        self.assertEqual(result["score"], 20)

    def test_punycode_domain(self):
        result = analyse_url(
            "https://xn--example-9d0b.com"
        )

        self.assertTrue(result["valid"])
        self.assertEqual(result["score"], 40)

    def test_at_symbol(self):
        result = analyse_url(
            "https://example.com@evil.com"
        )

        self.assertTrue(result["valid"])
        self.assertEqual(result["score"], 50)

    def test_invalid_url(self):
        result = analyse_url("not a valid url")

        self.assertFalse(result["valid"])
        self.assertEqual(result["risk"], "Invalid URL")


if __name__ == "__main__":
    unittest.main(verbosity=2)
