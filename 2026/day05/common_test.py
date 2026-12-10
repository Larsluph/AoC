import unittest

from common import Microwave, Operation


class TestParser(unittest.TestCase):
    microwave: Microwave

    def setUp(self) -> None:
        self.microwave = Microwave()

    def test_tokenize_append(self):
        self.assertEqual(Microwave.tokenize("[123]"), (Operation.APPEND, 123, None), "APPEND")

    def test_process_append(self):
        self.microwave.process_token(Operation.APPEND, 3)
        self.assertEqual(self.microwave.value, 3, "first op APPEND")
        self.microwave.process_token(Operation.APPEND, 3)
        self.assertEqual(self.microwave.value, 33, "APPEND")

    def test_tokenize_multiply(self):
        self.assertEqual(Microwave.tokenize("[*123]"), (Operation.MULTIPLY, 123, None), "MULTIPLY")

    def test_process_multiply(self):
        self.microwave.process_token(Operation.MULTIPLY, 11)
        self.assertEqual(self.microwave.value, 0, "first op MULTIPLY")
        self.microwave.process_token(Operation.APPEND, 123)
        self.microwave.process_token(Operation.MULTIPLY, 11)
        self.assertEqual(self.microwave.value, 1353, "MULTIPLY")

    def test_tokenize_divide(self):
        self.assertEqual(Microwave.tokenize("[/123]"), (Operation.DIVIDE, 123, None), "DIVIDE")

    def test_process_divide(self):
        self.microwave.process_token(Operation.APPEND, 118)
        self.microwave.process_token(Operation.DIVIDE, 7)
        self.assertEqual(self.microwave.value, 16, "DIVIDE")
        self.microwave.process_token(Operation.DIVIDE, 7)
        self.assertEqual(self.microwave.value, 2, "rounded DIVIDE")

    def test_tokenize_replace(self):
        self.assertEqual(Microwave.tokenize("[123->456]"), (Operation.REPLACE, 123, 456), "REPLACE")

    def test_process_first_replace(self):
        self.microwave.process_token(Operation.REPLACE, 0, 8)
        self.assertEqual(self.microwave.value, 8, "first op REPLACE")

    def test_process_replace(self):
        self.microwave.process_token(Operation.APPEND, 101)
        self.microwave.process_token(Operation.REPLACE, 1, 8)
        self.assertEqual(self.microwave.value, 808, "REPLACE")

    def test_tokenize_octal(self):
        self.assertEqual(Microwave.tokenize("[oct]"), (Operation.OCTAL, None, None), "OCTAL")

    def test_process_octal(self):
        self.microwave.process_token(Operation.APPEND, 123)
        self.microwave.process_token(Operation.OCTAL)
        self.assertEqual(self.microwave.value, 173, "OCTAL")
        self.microwave.process_token(Operation.OCTAL)
        self.assertEqual(self.microwave.value, 255, "OCTAL2")

    def test_tokenize_backspace(self):
        self.assertEqual(Microwave.tokenize("[bksp]"), (Operation.BACKSPACE, None, None), "BACKSPACE")

    def test_process_backspace(self):
        self.microwave.process_token(Operation.APPEND, 26)
        self.microwave.process_token(Operation.BACKSPACE)
        self.assertEqual(self.microwave.value, 2, "BACKSPACE")
        self.microwave.process_token(Operation.BACKSPACE)
        self.assertEqual(self.microwave.value, 0, "BACKSPACE single digit")
        self.microwave.process_token(Operation.BACKSPACE)
        self.assertEqual(self.microwave.value, 0, "BACKSPACE empty")


if __name__ == '__main__':
    unittest.main()
