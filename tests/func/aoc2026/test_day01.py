import pytest
from aoc2026.day01 import Run_2026_01


class Test_2026_01:
    def setup_class(self):
        self.day = Run_2026_01()

    def test_bringup_a(self):
        assert self.day.run_part("a", "test1") == 186276

    def test_bringup_b(self):
        assert self.day.run_part("b", "test1") == 193050

    def test_regression_a(self):
        assert self.day.run_part("a") == 609261609

    def test_regression_b(self):
        assert self.day.run_part("b") == 136550880
