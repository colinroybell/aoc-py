import pytest
from aoc2026.day03 import Run_2026_03


class Test_2026_03:
    def setup_class(self):
        self.day = Run_2026_03()

    # Didn't download all tests

    def test_bringup_a_1(self):
        assert self.day.run_part("a", "test1") == 1

    def test_bringup_a_8(self):
        assert self.day.run_part("a", "test8") == 2

    def test_bringup_a_9(self):
        assert self.day.run_part("a", "test9") == 5

    def test_bringup_a_10(self):
        assert self.day.run_part("a", "test10") == 30

    def test_bringup_b_7(self):
        assert self.day.run_part("b", "test17") == 5

    def test_bringup_b_8(self):
        assert self.day.run_part("b", "test18") == 196

    def test_regression_a(self):
        assert self.day.run_part("a") == 306

    @pytest.mark.skip
    def test_regression_b(self):
        assert self.day.run_part("b") == 0
