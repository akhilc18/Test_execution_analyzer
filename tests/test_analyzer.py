import unittest

from main import analyze_results


class TestAnalyzer(unittest.TestCase):

    def test_total_count(self):

        results = ["PASS", "FAIL", "PASS"]

        summary = analyze_results(results)

        self.assertEqual(summary["total"], 3)

    def test_pass_percentage(self):

        results = ["PASS", "FAIL", "PASS"]

        summary = analyze_results(results)

        self.assertAlmostEqual(
            summary["pass_percentage"],
            66.6666666667
        )

    def test_empty_results(self):

        summary = analyze_results([])

        self.assertEqual(summary["total"], 0)


if __name__ == "__main__":
    unittest.main()