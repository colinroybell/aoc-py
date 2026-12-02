import pytest
from aoc2026.day02 import Run_2026_02


class Test_2026_02:
    def setup_class(self):
        self.day = Run_2026_02()

    def test_bringup_a_1(self):
        assert self.day.run_part("a", ["obbvb"]) == 16

    def test_bringup_a_2(self):
        assert self.day.run_part("a", ["roygbv"]) == 11

    def test_bringup_a_3(self):
        assert self.day.run_part("a", ["vbgyor"]) == 30

    def test_bringup_a_4(self):
        assert self.day.run_part("a", ["vvvvvv"]) == 35

    def test_bringup_b_1(self):
        assert self.day.run_part("b", ["rybryb"]) == 32

    def test_bringup_b_2(self):
        assert self.day.run_part("b", ["vrvbvg"]) == 33

    def test_bringup_b_3(self):
        assert self.day.run_part("b", ["groovyyoyo"]) == 55

    def test_bringup_b_4(self):
        assert self.day.run_part("b", ["roygbvroygbvroygbv"]) == 103

    def test_regression_a(self):
        assert self.day.run_part("a") == 3865

    def test_regression_b(self):
        assert self.day.run_part("b") == 6271
