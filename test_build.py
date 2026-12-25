import unittest
from build import EFFECTS, ROOT, contrast, generate, render


class PilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.views = generate()

    def test_balance_and_range(self):
        self.assertEqual(len(self.views), 9)
        for key, view in self.views.items():
            q, w = key.split("-")
            self.assertEqual(view["agents"], 160)
            self.assertEqual(view["calls"], 160*int(w)*(20 if q == "All" else 10))
            for v, low, high in view["effects"].values():
                self.assertTrue(-8 <= low <= v <= high <= 8)

    def test_known_contrasts(self):
        cells = [[a]*40 for a in [60, 62, 65, 68]]
        self.assertEqual([contrast(cells, x)[0] for x in EFFECTS.values()], [5.5, 2.5, 1])

    def test_agent_variance(self):
        cells = [[1, 3]]*4
        self.assertEqual(contrast(cells, EFFECTS["Coaching"]), [0, -1.96, 1.96])

    def test_export(self):
        page = render(self.views)
        self.assertEqual(page, (ROOT/"dashboard.html").read_text(encoding="utf8"))
        self.assertNotIn("__VIEWS__", page)
        self.assertNotIn("https://", page)
        self.assertEqual(self.views["All-6"]["effects"]["Coaching"], [4.47, 2.47, 6.47])
