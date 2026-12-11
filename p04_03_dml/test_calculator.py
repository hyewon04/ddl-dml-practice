import pytest
from calculator import Calculator


class TestCalculator:

    @classmethod
    def setup_class(cls):
        """ 클래스 테스트 시작 전 1회 실행 """
        print("\n==========setup_class==========")

    @classmethod
    def teardown_class(cls):
        """ 클래스 테스트 종료 후 1회 실행 """                                     
        print("\n==========teardown_classs==========")

    def setup_method(self):
        """ 각 테스트 실행 전 실행 """
        print("\n----------setup_method----------")

        self.calculator = Calculator()

    def teardown_method(self):
        """ 각 테스트 실행 후 실행 """
        print("\n----------teardown_method----------")

    def test_add(self):
        """ 덧셈 테스트 """
        result=self.calculator.add(10,20)

        assert result == 30

    def test_multiply(self):
        """ 곱셈 테스트 """
        result = self.calculator.multiply(10,20)

        assert result == 200

    def test_divide(self):
        """ 나눗셈 테스트 """
        result = self.calculator.divide(20,10)
        assert result == 2

    def test_divide_zero(self):
        """ 0으로 나누기 예외 테스트 """

        with pytest.raises(ValueError):
            self.calculator.divide(20,0)