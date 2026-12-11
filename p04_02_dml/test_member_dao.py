import pytest

from uuid import uuid4

from member_dao import MemberDAO
from member_dto import MemberDTO

class TestMemberDao:
    """ 회원관리 DAO 테스트 클래스 """

    def test_do_select_one(self):
        """
        단건 조회
        1. 단건 등록
        2. 단건 조회
        3. 등록 데이터 조회 데이터 비교
        """
        # 1.
        assert self.dao.do_save(self.member) == 1

        # 2.
        out_member= self.dao.do_select_one(self.member)
        print("out_member:", out_member)
        assert out_member is not None

        # 3 
        assert out_member.user_id == self.member.user_id
        assert out_member.name == self.member.name
        assert out_member.password == self.member.password


    @pytest.mark.skip
    def test_do_save(self):
        """ 회원 등록 """
        print("\n*****test_do_save*****")

        result = self.dao.do_save(self.member)
        print("result:", result)
        assert result == 1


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

        self.dao    = MemberDAO()
        self.member = MemberDTO(user_id="user01", 
                                name="홍길동", 
                                password="4321a", 
                                reg_dt="")

        # 이전 테스트데이터 삭제
        self.dao.do_delete(self.member)

    def teardown_method(self):
        """ 각 테스트 실행 후 실행 """
        print("\n----------teardown_method----------")
        # 이전 테스트데이터 삭제
        self.dao.do_delete(self.member)