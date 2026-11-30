
import unittest
from email_validator import is_valid_email


class TestEmailValidator(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(is_valid_email("patient@gmail.com"))


if __name__ == "__main__":
    unittest.main()
