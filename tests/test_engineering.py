"""Independent numerical checks of the test stand decisions."""

import unittest


def thermal_run(width, conductance, period=10, energy=60):
    """Time-step C dθ/dt = P - Gθ from cold, without an exponential solution.

    Use the trapezoidal rule on each constant-power interval, landing
    exactly on the two switches. Integrate the rise over the last cycle.
    """
    rise = 0.0
    peaks = []
    for _ in range(40):
        area = peak = 0.0
        for power, duration in [(energy / width, width), (0, period - width)]:
            if duration == 0:
                continue
            steps = round(duration * 100)
            dt = duration / steps
            loss = conductance * dt / 2
            for _ in range(steps):
                end = ((4 - loss) * rise + dt * power) / (4 + loss)
                area += dt * (rise + end) / 2
                peak = max(end, peak)
                rise = end
        peaks.append(peak)
    return peaks[0], peaks[-1], area / period


class HeaterTests(unittest.TestCase):
    def test_cold_and_repeating_pulses(self):
        first, peak, mean = thermal_run(5, 0.4)
        self.assertAlmostEqual(first, 11.804080, delta=2e-6)
        self.assertAlmostEqual(peak, 18.673780, delta=2e-6)
        self.assertAlmostEqual(mean, 15)
        self.assertGreater(thermal_run(5, 0.4, period=10.664)[1], 18)
        self.assertLess(thermal_run(5, 0.4, period=10.665)[1], 18)

    def test_fixed_energy_and_fixed_power(self):
        for conductance, shortest in [(0.36, 9), (0.40, 6), (0.44, 5)]:
            with self.subTest(conductance=conductance):
                widths = range(5, 11)
                peaks = [thermal_run(d, conductance)[1] for d in widths]
                self.assertTrue(all(a > b for a, b in zip(peaks, peaks[1:])))
                self.assertEqual(next(d for d, p in zip(widths, peaks) if p <= 18), shortest)
                self.assertAlmostEqual(peaks[-1], 6 / conductance)
                fixed_power = [thermal_run(d, conductance, energy=12*d)[1] for d in widths]
                self.assertTrue(all(a < b for a, b in zip(fixed_power, fixed_power[1:])))
        self.assertAlmostEqual(thermal_run(8, 0.36)[1], 18.018393, delta=2e-6)
