import unittest

from faqgaps import gaps

FAQS = [("How do I renew a book?", "Use your account.")]


class GapsTest(unittest.TestCase):
    def test_covered_question_is_dropped(self):
        self.assertEqual(gaps(["Can I renew a book"], FAQS), [])

    def test_repeats_are_grouped_and_ranked(self):
        asked = ["Do you have a 3D printer?", "Is there a 3D printer here?", "Are dogs allowed?"]
        result = gaps(asked, FAQS)
        self.assertEqual([len(g) for g in result], [2, 1])

    def test_empty_question_ignored(self):
        self.assertEqual(gaps(["", "how do i"], FAQS), [])


if __name__ == "__main__":
    unittest.main()
