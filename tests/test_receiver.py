"""Numerical cross-checks for the opening calculus chapter, using the underlying models."""

import cmath
import itertools
import math
import re
import unittest
from math import pi
from pathlib import Path


def reflected(mhz, pf):
    # Compute the voltage wave from a complex impedance in SI units.
    omega = 2*pi*mhz*1e6
    load = 50 + 1j*omega*250e-9 + 1/(1j*omega*pf*1e-12)
    return (load-50)/(load+50)


def rc_gain(frequency, tau, buffered):
    # Apply unit voltage. Eliminate the output node by working with admittances.
    y = 2j*pi*frequency*tau  # shunt admittance in units of 1/R
    branch = 0 if buffered else 1/(1+1/y)
    first = 1/(1+y+branch)
    return abs(first/(1+y))


def panel(height, rings, field):
    # Midpoints of circular rings on the unit disk.
    radii = ((i+0.5)/rings for i in range(rings))
    if field:
        return math.fsum(height*r/math.hypot(height, r)**3 for r in radii)/rings
    return math.fsum(r/math.hypot(height, r) for r in radii)/rings


class FrontEndTests(unittest.TestCase):
    def test_center_and_detuning(self):
        center = 1e12/((2*pi*100e6)**2 * 250e-9)
        self.assertAlmostEqual(abs(reflected(100, center)), 0)
        h = 1e-6
        slope = (reflected(100*(1+h), center)-reflected(100*(1-h), center))/(2*h)
        self.assertAlmostEqual(slope, 1j*pi)
        self.assertAlmostEqual(abs(reflected(101, center))**2, 0.00097626)

    def test_band_and_tolerance(self):
        for nominal, tolerance, expected in [(10.13212, .01, .10871),
                                              (10.24572, .01, .09804),
                                              (10.25904, .02, .10647)]:
            def worst(cap):
                return max(abs(reflected(90+i/10, cap*(1+j*tolerance/10)))**2
                           for i in range(201) for j in range(-10, 11))
            value = worst(nominal)
            self.assertAlmostEqual(value, expected, delta=5e-6)
            if nominal > 10.2:
                for shift in [-.001, .001]:
                    self.assertLess(value, worst(nominal+shift))

    def test_alias_and_buffered_extremes(self):
        for n in range(25):
            self.assertAlmostEqual(math.cos(2*pi*24*n/25+.47), math.cos(2*pi*n/25-.47))
        self.assertAlmostEqual(rc_gain(1000, 22.05e-6, True), .98117, delta=5e-6)
        self.assertAlmostEqual(rc_gain(24000, 19.95e-6, True), .09950, delta=5e-6)

    def test_loaded_ladder(self):
        self.assertAlmostEqual(rc_gain(1000, 21e-6, False), .94400, delta=5e-6)
        self.assertAlmostEqual(rc_gain(24000, 21e-6, False), .07630, delta=5e-6)
        for frequency, cutoff, target in [(1000, 12.210, .98), (24000, 17.605, .10)]:
            self.assertGreater(rc_gain(frequency, (cutoff-.001)*1e-6, False), target)
            self.assertLess(rc_gain(frequency, (cutoff+.001)*1e-6, False), target)

    def test_disk_potential(self):
        for height, error in [(4, .0153882), (5, .00990195)]:
            actual = panel(height, 10000, False)
            self.assertAlmostEqual(.5/height/actual-1, error)
        self.assertAlmostEqual(panel(0, 100, False), 1)

    def test_disk_field_resolution(self):
        u = .001
        self.assertAlmostEqual(panel(u, 100, True), .4692761)
        self.assertAlmostEqual(panel(u, 200000, True), .999, delta=2e-6)
        radius = .009860223756
        # Scale the integration radius, then compare with the full disk.
        self.assertAlmostEqual(panel(u/radius, 20000, True), .9*.999, delta=1e-7)
        for height in [.01, .5, 3]:
            h = 1e-6
            slope = (panel(height+h, 50000, False)-panel(height-h, 50000, False))/(2*h)
            self.assertAlmostEqual(-slope, 1-height/math.hypot(height, 1), delta=2e-7)


def response(weights, offset_hz):
    # Mix and sum the actual time samples, retaining phase.
    return sum(w * cmath.exp(2j*pi*offset_hz*n/64000)
               for n, w in enumerate(weights))/len(weights)


class MeasurementTests(unittest.TestCase):
    def test_printed_curve_samples(self):
        figures = Path(__file__).resolve().parents[1] / 'scripts' / 'receiver-figures.tex'
        plots = re.findall(r'plot coordinates \{([^}]+)\}', figures.read_text())
        self.assertEqual(len(plots), 3)
        for plot, freq, factor in zip(plots, (90, 110, None), (.99, 1.01, None)):
            points = re.findall(r'\((\d+),([\d.]+)\)', plot)
            self.assertEqual(len(points), 13 if freq else 21)
            for x, y in points:
                if freq:
                    cap = (.996 + .0025*int(x))*factor*100/(pi*pi)
                    self.assertAlmostEqual(8+float(y), 100*abs(reflected(freq, cap))**2, delta=5e-5)
                else:
                    self.assertAlmostEqual(float(y), 1-.99**int(x), delta=5e-6)

    def test_record_length(self):
        feasible = []
        for n, target in [(16, .99361), (32, .97452), (64, .90034), (128, .63664)]:
            gains = [response([1]*n, hz) for hz in range(-250, 251)]
            minimum = min(map(abs, gains))
            self.assertAlmostEqual(minimum, target, delta=5e-6)
            self.assertAlmostEqual(cmath.phase(gains[-1]), pi*250*(n-1)/64000)
            if minimum >= .95:
                feasible.append(n)
        self.assertEqual(max(feasible), 32)
        self.assertAlmostEqual(abs(response([1]*256, 250)), 0)

    def test_leakage_and_noise(self):
        taper = [1-math.cos(2*pi*n/32) for n in range(32)]
        for weights, off_bin, one_bin, noise in [
                ([1]*32, 1.00853, 0, 1), (taper, .24621, 5, 1.5)]:
            self.assertAlmostEqual(response(weights, 0), 1)
            self.assertAlmostEqual(10*abs(response(weights, 4500)), off_bin, delta=5e-6)
            self.assertAlmostEqual(10*abs(response(weights, 2000)), one_bin)
            self.assertAlmostEqual(sum(w*w for w in weights)/32, noise)

    def test_shared_pickup(self):
        # Enumerate independent symmetric inputs with the specified variances.
        errors = [(z+a, 2*z+b) for z, a, b in itertools.product((-2, 2), (-1, 1), (-1, 1))]

        def variance(w):
            return sum((w*x+(1-w)*y)**2 for x, y in errors)/len(errors)

        self.assertEqual([variance(w) for w in [0, 1, 1.5, 2]], [17, 5, 3.5, 5])
        self.assertEqual(min(range(-200, 301), key=lambda i: variance(i/100)), 150)
        self.assertEqual(min(range(101), key=lambda i: variance(i/100)), 100)

    def test_calibration_schedule(self):
        def variance(n):
            return sum((3/n if j < n else 1/(64-n))**2 for j in range(64))

        self.assertEqual(min(range(1, 64), key=variance), 48)
        self.assertAlmostEqual(variance(48), .25)
        self.assertAlmostEqual(variance(32), .3125)
        reference = {j for k in range(8) for j in (4*k+1, 62-4*k)}
        self.assertEqual(len(reference), 16)
        self.assertEqual({j//4 for j in reference}, set(range(16)))

        def read(ref, slope):
            return sum(-(5+j*slope)/16 if j in ref else (7+j*slope)/48 for j in range(64))

        self.assertAlmostEqual(read(range(48, 64), .01)-2, -.32)
        for slope in [-1, .01, 2]:
            self.assertAlmostEqual(read(reference, slope), 2)

    def test_scan_thresholds(self):
        # Integrate the voltage densities directly, with no inverse-tail routine.
        def probability(threshold, mean):
            dx = .0002
            return dx*math.sqrt(2/pi)*math.fsum(
                math.exp(-2*(threshold+(j+.5)*dx-mean)**2) for j in range(35000))

        for count, t, pd in [(1, 1.16317394, .99625), (100, 1.85888029, .90012)]:
            self.assertAlmostEqual(1-(1-probability(t, 0))**count, .01)
            self.assertAlmostEqual(probability(t, 2.5), pd, delta=5e-6)
        self.assertAlmostEqual(1-(1-probability(1.16317394, 0))**100, .633968, delta=1e-6)
        self.assertAlmostEqual(100*probability(1.85951, 0), .01, delta=2e-7)

    def test_estimated_noise_reference(self):
        # Integrate over the gamma density of the sum of 16 unit exponential powers.
        def crossing(multiplier, power_ratio):
            dx = .005
            return dx * math.fsum(x**15 * math.exp(-x) *
                                 math.exp(-multiplier*x/(16*power_ratio))
                                 for x in (j*dx for j in range(16000))) / math.factorial(15)

        self.assertAlmostEqual(crossing(math.log(100), 1), .0174703)
        self.assertAlmostEqual(crossing(5.33634291, 1), .01)
        self.assertAlmostEqual(crossing(5.33634291, 10), .5915977)


class CalculusFormTests(unittest.TestCase):
    """Check the dimensionless problems directly, independent of the circuit models."""

    def test_common_zero(self):
        def pair(x):
            f = pi*(x-1/x)/2
            return f, f*f/(1+f*f)

        h = 1e-6
        for i, slope in enumerate((pi, 0)):
            self.assertAlmostEqual((pair(1+h)[i]-pair(1-h)[i])/(2*h), slope)
        self.assertAlmostEqual(pair(1+h)[1]/h**2, pi*pi, delta=2e-5)
        self.assertAlmostEqual(pair(1.01)[1], .00097626)
        self.assertAlmostEqual(pair(.9)[1], pair(1/.9)[1])

    def test_two_corners(self):
        for eta, c, answer in [(.01, 1, .10871), (.01, 1.011212232, .09804),
                               (.02, 1.012526223, .10647)]:
            def worst(scale):
                values = []
                for x in (.9, 1.1):
                    for err in (-eta, eta):
                        r = pi/2*(x-1/(x*scale*(1+err)))
                        values.append(r*r/(1+r*r))
                return max(values)

            self.assertAlmostEqual(worst(c), answer, delta=5e-6)
            if c > 1:
                for step in (-.0001, .0001):
                    self.assertGreater(worst(c+step), worst(c))

    def test_interval_and_coefficient(self):
        def product(x, *coords):
            return math.prod(1/math.hypot(1, x*t) for t in coords)

        a = 15/112
        for x, sign, target in [(1, 1, .98), (24, -1, .10)]:
            coord = a*(1+sign/15)
            self.assertAlmostEqual(product(x, coord, coord), target)

        def crossing(b, level):
            lo, hi = 0, 10
            for _ in range(50):
                x = (lo+hi)/2
                if 1/math.sqrt(1+b*x*x+x**4) > level:
                    lo = x
                else:
                    hi = x
            return (lo+hi)/2

        self.assertAlmostEqual(crossing(7, .98), .07671672)
        self.assertAlmostEqual(crossing(7, .10)/24, .11061312)
        for b, feasible in [(2, True), (2.72041, True), (2.72042, False), (7, False)]:
            self.assertEqual(crossing(b, .1)/24 <= crossing(b, .98), feasible)

    def test_weighted_sum_minimum(self):
        def length(t, x):
            weights = [1-t*math.cos(pi*n/16) for n in range(32)]
            return abs(response(weights, 2000*x))

        t = .806123847
        self.assertAlmostEqual(length(t, 2.25), .00435266)
        for step in (-.0001, .0001):
            self.assertLess(length(t, 2.25), length(t+step, 2.25))
        self.assertAlmostEqual(length(.06, 1), .03)
        self.assertGreater(length(.06, 2.25), .093)

    def test_integrated_square(self):
        def cost(a, w):
            def square(x):
                p = 3+2*a*math.sin(x)+math.cos(x)
                q = 3+4*a*math.sin(x)+math.cos(2*x)
                return (w*p+(1-w)*q-3)**2
            return sum(square(pi*k/256) for k in range(512))/256

        for a, w, value in [(0, .5, .5), (.5, 1, 2), (1, 1.5, 3.5), (2, 11/6, 4.5)]:
            self.assertAlmostEqual(cost(a, w), value)
            for step in (-.01, .01):
                self.assertLess(value, cost(a, w+step))
        self.assertAlmostEqual(cost(1, 2), 5)

    def test_second_moments(self):
        r = {j for k in range(8) for j in (4*k+1, 62-4*k)}
        s = set(range(64))-r
        for power, difference in enumerate([0, 0, -20]):
            def mean(group):
                return sum(j**power for j in group)/len(group)
            self.assertAlmostEqual(mean(s)-mean(r), difference)

    def test_integral_limits(self):
        self.assertLess(1-.99**68, .5)
        self.assertGreater(1-.99**69, .5)
        # Midpoint integration of the exponential representation of k_m.
        c = math.log(100)
        values = [c*math.fsum(math.exp((j+.5)*c/(5000*m)) for j in range(5000))/5000
                  for m in [1, 16, 100, 1000000]]
        self.assertTrue(all(a > b for a, b in zip(values, values[1:])))
        self.assertAlmostEqual(values[1], 5.33634291)
        self.assertAlmostEqual(values[-1], c, delta=.000011)
        self.assertAlmostEqual(math.exp(-c/10), .63095734)
