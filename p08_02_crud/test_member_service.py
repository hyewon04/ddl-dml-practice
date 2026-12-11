import pytest
from email_sender_factory import get_email_sender
from member_dao import MemberDAO
from member_dto import MemberDTO
from member_service import MemberService
from search_dto import SearchDTO
from user_grade import UserGrade


class RollbackMemberDAO(MemberDAO):
    """Rollback 테스트 전용 DAO

    Args:
        MemberDAO (_type_)
    """
    def __init__(self):
        super().__init__()

        #정상적으로 update된 회원 기록
        self.updated_members = []

    def do_update(self, conn, member):
        """부모 클래스 do_updatd() 오버라이딩

        Args:
            conn (_type_): oracledb:Connection
            member (_type_): MemberDTO

        Returns:
            _type_: _description_
        """
        # user04 처리 시 강제 예외 발생
        if member.user_id == "user04":
            raise RuntimeError("강제 등급 승급 오류")

        # 부모 클래스의 실제 update 호출
        result = super().do_update(conn,member)

        # 수정 건수 검증
        assert result == 1

        self.updated_members.append(member.user_id)

        return result 



class TestMemberService:
    """ 회원관리 Service 테스트 클래스 """


    @pytest.mark.skip
    def test_upgrade_levels_rollback(self):
        """ 회원 등급 승급 ROLLBACK 테스트 """
        print("\n*****test_upgrade_levels_rollback*****")
        # 1. 기존 테스트 회원 삭제
        for member in self.members:
            self.service.do_delete(member)

        # 2. 테스트 회원 등록
        for member in self.members:
            assert self.service.do_save(member) == 1

        # 3. 테스트 전용 DAO 생성
        rollback_dao = RollbackMemberDAO()

        # 4. MemberService에 테스트 dao 적용
        self.service.dao = rollback_dao

        # 5. 회원 등급 승급 및 예외 발생
        with pytest.raises(
            RuntimeError,
            match= "강제 등급 승급 오류"
        ):
            self.service.upgrade_levels()

        # 6. user02가 실제 update 되었는지 검증 
        print("^^^rollback_dao.updated_members:", rollback_dao.updated_members)
        assert self.member02.user_id in rollback_dao.updated_members

        #  ROLLBACK 이후 회원 등급 검증
        self.check_grade(self.member01,UserGrade.BASIC)
        self.check_grade(self.member02,UserGrade.BASIC)
        self.check_grade(self.member03,UserGrade.SILVER)
        self.check_grade(self.member04,UserGrade.SILVER)
        self.check_grade(self.member05,UserGrade.GOLD)       


    def can_upgrade_level(self):
        """ 회원 등급 승급 가능 여부 테스트"""
        print("\n*****test_upgradeLevels*****")

        assert self.service.can_upgrade_level(self.member01) is False
        assert self.service.can_upgrade_level(self.member02) is True
        assert self.service.can_upgrade_level(self.member03) is False
        assert self.service.can_upgrade_level(self.member04) is True
        assert self.service.can_upgrade_level(self.member05) is False

    def check_grade(self, member:MemberDTO, expected_grade:UserGrade):
        """회원 등급 검증

        Args:
            member (MemberDTO): 회원
            expected_grade (UserGrade): 예상 등급
        """

        # DB에서 회원 조회
        out_member = self.service.do_select_one(member)
        assert out_member is not None

        # 예상 등급, 실제 등급 비교
        assert out_member.grade == expected_grade
        print(f'{member.user_id}:{member.grade.name}->{out_member.grade.name}')

    @pytest.mark.skip
    def test_upgradeLevels(self):
        """ 회원 등급 승급 테스트
           BASIC 유지
           BASIC -> SILVER 등업
           SILVER 유지
           SILVER -> GOLD 등업
           GOLD 유지
           -------------------------
           1. 기존 테스트 회원 삭제
           2. 회원 5명 등록
           3. 회원 등급 승급
           4. 회원 등급 검증
        """
        print("\n*****test_upgradeLevels*****")

        # 1. 기존 테스트 회원 삭제
        for member in self.members:
            #print(member)
            self.service.do_delete(member)

        # 2. 회원 5명 등록
        for member in self.members:
            assert self.service.do_save(member) == 1
        # 2.1 회원 5명 등록 확인
        assert self.service.get_count() == 5

        # 3. 회원 등급 승급
        self.service.upgrade_levels()

        # 4. 회원 등급 검증
        # BASIC 유지
        self.check_grade(self.member01,UserGrade.BASIC)
        # BASIC -> SILVER 등업
        self.check_grade(self.member02,UserGrade.SILVER)
        # SILVER 유지
        self.check_grade(self.member03,UserGrade.SILVER)
        # SILVER -> GOLD 등업
        self.check_grade(self.member04,UserGrade.GOLD)
        # GOLD 유지
        self.check_grade(self.member05,UserGrade.GOLD)

    @pytest.mark.skip
    def test_do_save(self):
        """ 단건 등록 Commit 
        # 1. 전체 삭제
        # 2. 단건 등록
        # 3. 단건 조회
        # 4. 등록과 비교
        """   
        print("\n*****test_do_save*****")

        # 1. 전체 삭제
        for member in self.members:
            #print(member)
            self.service.do_delete(member)

        # 2. 단건 등록
        assert self.service.do_save(self.member01) == 1
        assert self.service.get_count() == 1

        # 3. 단건 조회
        out_member = self.service.do_select_one(self.member01)
        print("out_member:", out_member)
        print("self.member01:", self.member01)
        self.same_member(out_member,self.member01)

    def teardown_method(self):
        """ 각 테스트 실행 후 실행 """
        print("\n----------teardown_method----------")   

    def setup_method(self):
        """ 각 테스트 실행 전 실행 
        1. MemberService
        2. MemberDTO 5명
           BASIC 유지
           BASIC -> SILVER 등업
           SILVER 유지
           SILVER -> GOLD 등업
           GOLD 유지
        3. members = []
        """
        print("\n----------setup_method----------")

        # 1.
        self.dao = MemberDAO()
        # 환경에 따른 이메일 전송 객체 생성
        email_sender = get_email_sender()

        print('email_sender:', email_sender)

        self.service = MemberService(dao = self.dao, email_sender=email_sender)

        # BASIC 유지
        self.member01 = MemberDTO( 
                user_id="user01", 
                name="홍길동", 
                password="4321a",
                login=MemberService.MIN_LOGIN_FOR_SILVER - 1, 
                recommend=MemberService.MIN_RECOMMEND_FOR_GOLD - 30, 
                grade=UserGrade.BASIC, 
                email='lovebab@gmail.com',
                reg_dt = "2026/11/25",
                no=0, total_cnt=0
            )
        # BASIC -> SILVER 등업
        self.member02 = MemberDTO( 
                user_id="user02", 
                name="홍길동02", 
                password="4321a",
                login=MemberService.MIN_LOGIN_FOR_SILVER, 
                recommend=MemberService.MIN_RECOMMEND_FOR_GOLD - 2, 
                grade=UserGrade.BASIC, 
                email='lovebab@gmail.com',
                reg_dt = "2026/11/25",
                no=0, total_cnt=0
            )
        # SILVER 유지
        self.member03 = MemberDTO( 
                user_id="user03", 
                name="홍길동03", 
                password="4321a",
                login=MemberService.MIN_LOGIN_FOR_SILVER + 1, 
                recommend=MemberService.MIN_RECOMMEND_FOR_GOLD - 1, 
                grade=UserGrade.SILVER, 
                email='lovebab@gmail.com',
                reg_dt = "2026/11/25",
                no=0, total_cnt=0
            )
        # SILVER -> GOLD 등업
        self.member04 = MemberDTO( 
                user_id="user04", 
                name="홍길동04", 
                password="4321a",
                login=MemberService.MIN_LOGIN_FOR_SILVER + 11, 
                recommend=MemberService.MIN_RECOMMEND_FOR_GOLD, 
                grade=UserGrade.SILVER, 
                email='lovebab@gmail.com',
                reg_dt = "2026/11/25",
                no=0, total_cnt=0
            )
        #GOLD 유지
        self.member05 = MemberDTO( 
                user_id="user05", 
                name="홍길동05", 
                password="4321a",
                login=MemberService.MIN_LOGIN_FOR_SILVER + 50, 
                recommend=MemberService.MIN_RECOMMEND_FOR_GOLD + 7, 
                grade=UserGrade.GOLD, 
                email='lovebab@gmail.com',
                reg_dt = "2026/11/25",
                no=0, total_cnt=0
            )

        # 3.
        self.members = [
            self.member01,
            self.member02,
            self.member03,
            self.member04,
            self.member05
        ]

    def same_member(self, org_member:MemberDTO, vs_member:MemberDTO):
        assert org_member.user_id == vs_member.user_id
        assert org_member.name == vs_member.name
        assert org_member.password == vs_member.password
        assert org_member.login == vs_member.login
        assert org_member.recommend == vs_member.recommend
        assert org_member.grade.code == vs_member.grade.code
        assert org_member.email == vs_member.email
