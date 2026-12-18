import unittest

import demo


class TestDemo(unittest.TestCase):
    def facts(self, strategy):
        kept = strategy(demo.MESSAGES, demo.BUDGET)
        self.assertLessEqual(sum(map(demo.count, kept)), demo.BUDGET)
        return demo.retained(kept)

    def test_retained_facts(self):
        self.assertEqual(self.facts(demo.sliding), ["day"])
        self.assertEqual(self.facts(demo.keep_system), ["role", "day"])
        self.assertEqual(self.facts(demo.keep_head_tail),
                         ["role", "name", "allergy", "day"])


if __name__ == "__main__":
    unittest.main()
