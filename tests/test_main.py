import string
import unittest

from main import check_password, generate_password


class PasswordTests(unittest.TestCase):
    def test_good_password(self):
        self.assertTrue(check_password("Abcdef1!"))
        self.assertTrue(check_password("Qwerty2@"))

    def test_no_lowercase(self):
        self.assertFalse(check_password("ABCDEF1!"))

    def test_no_uppercase(self):
        self.assertFalse(check_password("abcdef1!"))

    def test_no_digit(self):
        self.assertFalse(check_password("Abcdefg!"))

    def test_no_special_symbol(self):
        self.assertFalse(check_password("Abcdef12"))

    def test_length_limits(self):
        self.assertFalse(check_password("Ab1!xyz"))
        self.assertTrue(check_password("Ab1!xyza"))
        self.assertTrue(check_password("Ab1!" + "x" * 16))
        self.assertFalse(check_password("Ab1!" + "x" * 17))

    def test_empty_password(self):
        self.assertFalse(check_password(""))

    def test_spaces_and_newline(self):
        for password in (" Abcdef1!", "Abc def1!", "Abcdef1! ", "Abcdef1!\n"):
            with self.subTest(password=password):
                self.assertFalse(check_password(password))

    def test_forbidden_characters(self):
        for password in ("Abcdef1?", "Абвгде1!", "Abcdef١!", "Abcdef1!🙂"):
            with self.subTest(password=password):
                self.assertFalse(check_password(password))

    def test_allowed_special_symbols(self):
        for symbol in "!@#$%":
            with self.subTest(symbol=symbol):
                self.assertTrue(check_password("Abcdef1" + symbol))

    def test_default_generation(self):
        password = generate_password()
        self.assertEqual(len(password), 12)
        self.assertTrue(check_password(password))

    def test_generation(self):
        for length in (8, 12, 20):
            for _ in range(10):
                password = generate_password(length)
                self.assertEqual(len(password), length)
                self.assertTrue(check_password(password))
                # Проверяем состав и независимо от регулярного выражения.
                self.assertTrue(any(c in string.ascii_lowercase for c in password))
                self.assertTrue(any(c in string.ascii_uppercase for c in password))
                self.assertTrue(any(c in "0123456789" for c in password))
                self.assertTrue(any(c in "!@#$%" for c in password))

    def test_wrong_generation_length(self):
        for length in (0, 7, 21, -1, 8.5, "12", True):
            with self.subTest(length=length), self.assertRaises(ValueError):
                generate_password(length)


if __name__ == "__main__":
    unittest.main()
