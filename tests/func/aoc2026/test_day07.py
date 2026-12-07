import pytest
from aoc2026.day07 import Run_2026_07
from utils.vec_2d import Vec2d


class Test_2026_07:
    def setup_class(self):
        self.day = Run_2026_07()

    def test_bringup_a(self):
        assert self.day.run_part("a", "test1") == Vec2d(10185, 13797)

    @pytest.mark.skip
    def test_bringup_b(self):
        assert self.day.run_part("b", "test1", target="SHOVEL") == Vec2d(10185, 13797)

    def test_regression_a(self):
        assert self.day.run_part("a") == Vec2d(19385, 14297)

    @pytest.mark.skip
    def test_regression_b(self):
        assert self.day.run_part("b") == Vec2d(12302, 19857)
