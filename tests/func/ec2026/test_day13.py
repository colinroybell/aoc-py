import pytest
from ec2026.day13 import Run_2026_13


class Test_2026_13:
    def setup_class(self):
        self.day = Run_2026_13()

    def test_bringup_1_1(self):
        assert self.day.run_part("1", "test1") == 5

    def test_bringup_1_2(self):
        assert self.day.run_part("1", "test2") == 7

    def test_bringup_1_3(self):
        assert self.day.run_part("1", "test3") == 9

    def test_bringup_2_1(self):
        assert self.day.run_part("2", "test4") == 21

    def test_bringup_2_2(self):
        assert self.day.run_part("2", "test5") == 135370

    def test_bringup_2_3(self):
        assert self.day.run_part("2", "test6", calib=True) == 135370

    @pytest.mark.skip
    def test_bringup_3(self):
        assert self.day.run_part("3", "test3") == 0

    def test_regression_1(self):
        assert self.day.run_part("1") == 26

    @pytest.mark.skip
    def test_regression_2(self):
        assert self.day.run_part("2") == 0

    @pytest.mark.skip
    def test_regression_3(self):
        assert self.day.run_part("3") == 0
