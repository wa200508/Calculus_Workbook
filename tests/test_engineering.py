"""Independent numerical checks of the integral and coupled system problems."""

import math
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


def average(signal, end, width, steps=400):
    """Direct midpoint quadrature, with the supplied end-of-window stamp."""
    return math.fsum(signal(end - (i + 0.5) * width / steps)
                     for i in range(steps)) / steps


class LoggerTests(unittest.TestCase):
    def test_end_stamp_and_off_frequency_residual(self):
        for width, residual in [(0.020, 0.04078948), (0.040, 0.04070899)]:
            # The physical midpoint is at zero. Vary the starting phase.
            for phase in [0, 0.62, 3.9]:
                def ramp(s):
                    return 4*s + 2*math.cos(100*math.pi*s + phase)

                reading = average(ramp, width/2, width)
                self.assertAlmostEqual(reading, 0)
                self.assertAlmostEqual(reading - 4*width/2, -2*width)
            ripple = average(lambda s: 2*math.cos(98*math.pi*s), width/2, width)
            self.assertAlmostEqual(abs(ripple), residual, delta=2e-6)

    def test_averaging_twice_on_curved_force(self):
        width = 0.020
        for frequency in [49, 49.5, 50, 51]:
            for sign in [-1, 1]:
                def signal(s):
                    return 3*s + 15*s*s + sign*2*math.cos(2*math.pi*frequency*s)

                reading = average(lambda s: average(signal, s, width), width, width)
                self.assertLess(abs(reading), 0.001834)
                long_reading = average(signal, width, 2*width)
                if frequency == 50:
                    self.assertAlmostEqual(reading, 0.001, delta=1e-8)
                    self.assertAlmostEqual(long_reading, 0.002, delta=2e-8)
                if frequency == 49:
                    self.assertGreater(abs(long_reading), 0.038)


def travels(k, c, fraction):
    """Solve the original static balances by elimination in bench coordinates."""
    a = k + c
    left, right = 100*fraction, 100*(1-fraction)
    second = (right + c*left/a) / (a - c*c/a)
    return (left + c*second)/a, second


class FixtureTests(unittest.TestCase):
    def test_relative_and_absolute_travel(self):
        for c, x, gap in [(0, 1, 1), (50, 0.75, 0.50), (150, 0.625, 0.25)]:
            first, second = travels(100, c, 1)
            self.assertAlmostEqual(first, x)
            self.assertAlmostEqual(first-second, gap)
        h = 0.01
        for i, slope in enumerate([-0.0025, 0.0025]):
            difference = travels(100, 50+h, 1)[i] - travels(100, 50-h, 1)[i]
            self.assertAlmostEqual(difference/(2*h), slope, delta=1e-10)

    def test_discrete_allocations(self):
        worst, balanced = [], []
        for n in range(11):
            k, c = 100+10*n, 50+10*(20-2*n)
            loads = [max(travels(k, c, j/100)) for j in range(101)]
            worst.append(max(loads))
            balanced.append(loads[50])
        self.assertEqual([n for n, x in enumerate(worst) if x <= 0.415], [9])
        self.assertAlmostEqual(worst[9], 0.414673046)
        self.assertEqual(balanced.index(min(balanced)), 10)
        self.assertAlmostEqual(balanced[10], 0.25)
