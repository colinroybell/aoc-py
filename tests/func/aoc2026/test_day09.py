import pytest
from aoc2026.day09 import Run_2026_09


class Test_2026_09:
    def setup_class(self):
        self.day = Run_2026_09()

    def test_bringup_a_1(self):
        assert self.day.run_part("a", "test1") == 290521

    def test_bringup_a_2(self):
        assert self.day.run_part("a", "test2") == 50104

    def test_bringup_a_3(self):
        assert self.day.run_part("a", "test3") == 1853455

    @pytest.mark.skip
    def test_bringup_b_1(self):
        assert self.day.run_part("b", "test1") == 662985

    @pytest.mark.skip
    def test_bringup_b_2(self):
        assert self.day.run_part("b", "test3") == 2663193

    def test_regression_a(self):
        assert self.day.run_part("a") == 8203509161

    @pytest.mark.skip
    def test_regression_b(self):
        assert self.day.run_part("b") == 0
