import unittest
from report import overall_result


def row(status):
    return ("Step", 5.0, 4.8, 5.2, status)


class TestOverallResult(unittest.TestCase):
    def test_all_pass(self):
        self.assertEqual(overall_result([row("PASS"), row("PASS")]), "PASS")

    def test_one_fail(self):
        self.assertEqual(overall_result([row("PASS"), row("FAIL")]), "FAIL")

    def test_no_rows(self):
        self.assertEqual(overall_result([]), "FAIL")

    def test_one_error(self):
        self.assertEqual(overall_result([row("ERROR"), row("PASS")]), "FAIL")


if __name__ == "__main__":
    unittest.main()