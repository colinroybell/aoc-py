import pytest
from ec2026.day14 import Run_2026_14


class Test_2026_14:
    def setup_class(self):
        self.day = Run_2026_14()

    def test_bringup_1(self):
        assert self.day.run_part("1", "test1") == 67

    def test_bringup_2_1(self):
        assert self.day.run_part("2", "test1") == 12

    def test_bringup_2_2(self):
        assert self.day.run_part("2", "test2") == 63

    def test_bringup_3_1(self):
        assert self.day.run_part("3", "test1") == 0

    def test_bringup_3_2(self):
        assert self.day.run_part("3", "test2") == 21

    def test_regression_1(self):
        assert self.day.run_part("1") == 273

    def test_regression_2(self):
        assert self.day.run_part("2") == 511

    def test_regression_3(self):
        assert self.day.run_part("3") == 1860
