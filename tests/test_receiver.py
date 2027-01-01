"""Numerical cross-checks for the receiver chapter, using the underlying models."""

import math
import unittest
from math import pi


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
