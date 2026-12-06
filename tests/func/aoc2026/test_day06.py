import pytest
from aoc2026.day06 import Run_2026_06
from utils.vec_2d import Vec2d


class Test_2026_06:
    def setup_class(self):
        self.day = Run_2026_06()

    def test_bringup_a(self):
        assert self.day.run_part("a", "test1") == 6

    def test_bringup_b(self):
        assert self.day.run_part(
            "b",
            "test1",
            target_id=7,
            target_coords=[[], Vec2d(11, 20), Vec2d(10, 22), Vec2d(12, 20)],
        ) == Vec2d(12, 22)

    def test_regression_a(self):
        assert self.day.run_part("a") == 1009

    def test_regression_b(self):
        assert self.day.run_part("b") == Vec2d(32, 40)
