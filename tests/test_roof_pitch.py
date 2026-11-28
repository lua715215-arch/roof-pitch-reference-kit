import math
import unittest

from roof_pitch import calculate


class RoofPitchTests(unittest.TestCase):
    def test_six_in_twelve(self) -> None:
        result = calculate(6, 12, 1000)
        self.assertAlmostEqual(result["pitch_per_12"], 6)
        self.assertAlmostEqual(result["angle_degrees"], 26.565051, places=6)
        self.assertAlmostEqual(result["slope_percent"], 50)
        self.assertAlmostEqual(result["slope_multiplier"], math.sqrt(1.25))
        self.assertAlmostEqual(result["sloped_area"], 1000 * math.sqrt(1.25))

    def test_rejects_zero_run(self) -> None:
        with self.assertRaises(ValueError):
            calculate(6, 0)


if __name__ == "__main__":
    unittest.main()
