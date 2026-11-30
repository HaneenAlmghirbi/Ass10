import unittest
from email_validator import is_valid_email


class TestEmailValidator(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(is_valid_email("patient@gmail.com"))

    def test_missing_at(self):
        self.assertFalse(is_valid_email("patientgmail.com"))

    def test_multiple_at(self):
        self.assertFalse(is_valid_email("patient@@gmail.com"))

    def test_missing_domain(self):
        self.assertFalse(is_valid_email("patient@"))

    def test_missing_local_part(self):
        self.assertFalse(is_valid_email("@gmail.com"))

    def test_domain_without_dot(self):
        self.assertFalse(is_valid_email("patient@gmail"))

    def test_email_with_spaces(self):
        self.assertFalse(is_valid_email("patient @gmail.com"))

    def test_empty_email(self):
        self.assertFalse(is_valid_email(""))

    def test_none_value(self):
        self.assertFalse(is_valid_email(None))


if __name__ == "__main__":
    unittest.main()
