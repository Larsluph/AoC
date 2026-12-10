import unittest

from part1 import Day5

class TestDay5(unittest.TestCase):
    day5: Day5

    def setUp(self):
        self.day5 = Day5('input_test.txt')

    def test_result(self):
        possible_outputs, total_sum = self.day5.run()
        self.assertIn(0, possible_outputs)
        self.assertIn(1, possible_outputs)
        self.assertIn(2, possible_outputs)
        self.assertIn(4, possible_outputs)
        self.assertIn(5, possible_outputs)
        self.assertIn(8, possible_outputs)
        self.assertIn(9, possible_outputs)
        self.assertIn(11, possible_outputs)
        self.assertIn(13, possible_outputs)
        self.assertIn(36, possible_outputs)
        self.assertIn(40, possible_outputs)
        self.assertIn(49, possible_outputs)
        self.assertIn(81, possible_outputs)
        self.assertIn(89, possible_outputs)
        self.assertIn(99, possible_outputs)
        self.assertIn(119, possible_outputs)
        self.assertIn(121, possible_outputs)
        self.assertIn(143, possible_outputs)
        self.assertIn(729, possible_outputs)
        self.assertIn(819, possible_outputs)
        self.assertIn(891, possible_outputs)
        self.assertIn(999, possible_outputs)
        self.assertEqual(4268, total_sum)

if __name__ == '__main__':
    unittest.main()
