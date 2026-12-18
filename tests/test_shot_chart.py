import json
import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from shot_chart.core import DEMO, analyze, chart_bars
from shot_chart.grafico import grafico_svg
from shot_chart.web import PAGE


class CoreTest(unittest.TestCase):
    def test_demo_math(self):
        r = analyze(DEMO)
        self.assertEqual(r["fieldGoalAttempts"], 51)
        self.assertEqual(r["totalPoints"], 8*2 + 5*2 + 4*2 + 3*3 + 6*3 + 7)
        self.assertEqual(r["effectiveFgPct"], round(100 * (26 + 4.5) / 51, 1))

    def test_corner_three_beats_midrange_per_shot(self):
        r = analyze(DEMO)
        zones = {z["zone"]: z for z in r["zones"]}
        self.assertGreater(zones["corner"]["pointsPerShot"], zones["mid"]["pointsPerShot"])
        self.assertEqual(r["bestZone"], "Corner three")

    def test_diet_shares_sum_near_100(self):
        r = analyze(DEMO)
        self.assertAlmostEqual(sum(z["dietSharePct"] for z in r["zones"]), 100.0, delta=0.6)

    def test_invalid_inputs_raise(self):
        for bad in ({**DEMO, "rimMade": 99}, {**DEMO, "arcAtt": -1},
                    {k: 0 for k in DEMO}):
            with self.assertRaises(ValueError):
                analyze(bad)

    def test_chart_is_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#4ade80", grafico_svg())
        self.assertEqual(len(chart_bars()), 6)

class TrilingualTest(unittest.TestCase):
    def test_i18n_keys_match(self):
        m = re.search(r"const I18N = (\{.*\});", PAGE)
        self.assertIsNotNone(m)
        i18n = json.loads(m.group(1))
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        self.assertEqual(set(i18n["en"]), set(i18n["pt"]))
        self.assertEqual(set(i18n["en"]), set(i18n["es"]))
        self.assertIn('data-lang="pt"', PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn('|| "en"', PAGE)

    def test_readmes_link_each_other(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            text = (root / name).read_text(encoding="utf-8")
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)
            self.assertIn("assets/demo.gif", text)


if __name__ == "__main__":
    unittest.main()
