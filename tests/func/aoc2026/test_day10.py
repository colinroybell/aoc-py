import pytest
from aoc2026.day10 import Run_2026_10


class Test_2026_10:
    def setup_class(self):
        self.day = Run_2026_10()

    def test_bringup_a_1(self):
        assert self.day.run_part("a", "test2") == 28

    def test_bringup_a_2(self):
        assert self.day.run_part("a", "test1") == 48384

    @pytest.mark.skip
    def test_bringup_b(self):
        assert self.day.run_part("b", "test1") == 0

    def test_regression_a(self):
        assert self.day.run_part("a") == 41844940800

    @pytest.mark.skip
    def test_regression_b(self):
        assert self.day.run_part("b") == 0
