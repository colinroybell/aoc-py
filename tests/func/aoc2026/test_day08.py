import pytest
from aoc2026.day08 import Run_2026_08


class Test_2026_08:
    def setup_class(self):
        self.day = Run_2026_08()

    def test_bringup_a(self):
        assert self.day.run_part("a", "test1") == "dceacbed"

    def test_bringup_b(self):
        assert self.day.run_part("b", "test1") == "edebcaac"

    def test_regression_a(self):
        assert self.day.run_part("a") == "qvbdtwnjwqjdtwqv"

    @pytest.mark.skip
    def test_regression_b(self):
        assert self.day.run_part("b") == 0
