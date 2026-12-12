import pytest
from aoc2026.day12 import Run_2026_12


class Test_2026_12:
    def setup_class(self):
        self.day = Run_2026_12()

    def test_bringup_a_1(self):
        assert self.day.run_part("a", "test1", levels=1) == 40

    def test_bringup_a_2(self):
        assert self.day.run_part("a", "test1") == 19472200

    def test_regression_a(self):
        assert self.day.run_part("a") == 975593185626494

    @pytest.mark.skip
    def test_regression_b(self):
        # Mark complete once we've done everything
        pass
