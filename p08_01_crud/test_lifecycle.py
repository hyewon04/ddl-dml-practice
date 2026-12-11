
class TestLIfeCycle:
    """ Pytest 라이프 사이클 """
    # setup_class : 클래스 테스트 시작 전 1회 실행
    # teardown_class: 클래스 테스트 종료 후 1회 실행
    # setup_method : 각 테스트 실행 전 실행
    # teardown_method : 각 테스트 실행 후 실행
    # test_*        : 테스트 메서드 지정

    @classmethod
    def setup_class(cls):
        """ 클래스 테스트 시작 전 1회 실행 """
        print(" ")
        print("="*35)
        print("setup_class")

    @classmethod
    def teardown_class(cls):
        """ 클래스 테스트 종료 후 1회 실행 """
                                             
        print("teardown_class")
        print("="*35)

    def setup_method(self):
        """ 각 테스트 실행 전 실행 """

        print("*"*30)
        print("setup_method")
        print("*"*30)

    def teardown_method(self):
        """ 각 테스트 실행 후 실행 """

        print("*"*30)
        print("teardown_method")
        print("*"*30)

    def test_one(self):
        """ 첫 번째 테스트 """

        print("-"*20)
        print("test_one")
        print("-"*20)

    def test_two(self):
        """ 첫 번째 테스트 """

        print("-"*20)
        print("test_two")
        print("-"*20)