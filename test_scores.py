import os
import tempfile
import unittest

import scores


class ScoresTest(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.path = os.path.join(self._tmpdir.name, "scores.json")

    def test_record_then_retrieve(self):
        scores.record_score("alice", 7, path=self.path)

        self.assertEqual(
            scores.top_scores(path=self.path),
            [{"name": "alice", "points": 7}],
        )

    def test_record_creates_file_on_first_write(self):
        self.assertFalse(os.path.exists(self.path))
        scores.record_score("alice", 1, path=self.path)
        self.assertTrue(os.path.exists(self.path))

    def test_top_scores_sorted_by_points_descending(self):
        scores.record_score("alice", 3, path=self.path)
        scores.record_score("bob", 9, path=self.path)
        scores.record_score("carol", 5, path=self.path)

        self.assertEqual(
            scores.top_scores(path=self.path),
            [
                {"name": "bob", "points": 9},
                {"name": "carol", "points": 5},
                {"name": "alice", "points": 3},
            ],
        )

    def test_top_scores_truncates_to_n(self):
        for i in range(15):
            scores.record_score("player{}".format(i), i, path=self.path)

        top = scores.top_scores(n=10, path=self.path)

        self.assertEqual(len(top), 10)
        self.assertEqual(top[0], {"name": "player14", "points": 14})
        self.assertEqual(top[-1], {"name": "player5", "points": 5})

    def test_top_scores_missing_file_returns_empty(self):
        self.assertEqual(scores.top_scores(path=self.path), [])

    def test_top_scores_corrupt_file_returns_empty(self):
        with open(self.path, "w") as f:
            f.write("not valid json {")

        self.assertEqual(scores.top_scores(path=self.path), [])

    def test_record_score_recovers_from_corrupt_file(self):
        with open(self.path, "w") as f:
            f.write("not valid json {")

        scores.record_score("alice", 4, path=self.path)

        self.assertEqual(
            scores.top_scores(path=self.path),
            [{"name": "alice", "points": 4}],
        )


if __name__ == "__main__":
    unittest.main()
