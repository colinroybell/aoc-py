import pytest
from aoc2026.day11 import Run_2026_11


class Test_2026_11:
    def setup_class(self):
        self.day = Run_2026_11()

    def test_bringup_a(self):
        assert self.day.run_part("a", "test1") == 3545

    def test_bringup_b(self):
        assert self.day.run_part("b", "test1") == 40

    def test_regression_a(self):
        assert self.day.run_part("a") == 3475220307

    @pytest.mark.slow
    # Very slow (30 minutes)
    def test_regression_b(self):
        assert self.day.run_part("b") == 144448761156520
