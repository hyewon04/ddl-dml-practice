from db_connection import DBConnection
from email_sender import EmailSender
from member_dao import MemberDAO
from member_dto import MemberDTO
from search_dto import SearchDTO
from user_grade import UserGrade


class MemberService:
    """ 회원 관리 서비스: 데이터 관리 및 비즈니스 로직을 담당 """

    # 50: 실버로 가기 위한 최소 로그인 횟수
    # 30: 골드로 가기 위한 최소 추천 횟수
    MIN_LOGIN_FOR_SILVER = 50
    MIN_RECOMMEND_FOR_GOLD = 30

    def __init__(self):
        self.dao = MemberDAO()

    def send_upgrade_email(self,member:MemberDTO,email_Sender:EmailSender) -> bool:
        """회원 등급 승급 안내 이메일 전송

        Args:
            member (MemberDTO): 승급 회원
            email_Sender (Email_Sender): 승급 이메일

        Returns:
            bool: 성공/실패
        """
        # email 주소 확인
        if not member.email:
            print(f'이메일 주소 없음:{member.user_id}')
            return False

        subject = f'[회원관리]{member.grade.name} 등급 승급 안내'

        content = f"""안녕하세요. {member.name}님!
        
회원 등급이 {member.grade.name} 등급으로 승급되었습니다.

-----------------------------------------------
회원 ID : {member.user_id}
회원 이름: {member.name}
회원 등급: {member.grade.name}
로그인 수: {member.login}
추천  수:  {member.recommend}
-----------------------------------------------

회원 등급 승급을 축하드립니다.
앞으로도 많은 이용 부탁드립니다.
감사합니다.
        """
        return email_Sender.send_email(
            receiver=member.email,
            subject=subject,
            content=content
        )


    def can_upgrade_level(self,member:MemberDTO) -> bool:
        """회원 등급 가능 여부 판단

        Args:
            member (MemberDTO): _description_

        Returns:
            bool: True(승급 대상)/False(승급 비대상)
        """

        if member.grade == UserGrade.BASIC:
            return member.login >= self.MIN_LOGIN_FOR_SILVER

        elif member.grade == UserGrade.SILVER:
            return member.recommend >= self.MIN_RECOMMEND_FOR_GOLD

        elif member.grade == UserGrade.GOLD:
            return False

        else:
            return False

        
    def upgrade_level(self,conn,member:MemberDTO) -> None:
        """ 개별 회원의 등급을 한 단계 승급 합니다. """

        # Next 등급
        member.upgrade_level()
        
        # 회원 등급 변경
        result=self.dao.do_update(conn, member)

        if result !=1:
            raise RuntimeError(f'회원 등급 변경 실패:{member.user_id}')

    def upgrade_levels(self):
        """ 전체 회원 등급 승급 
        1. 전체 회원 조회
        2. 등업 대상 선정
        3. 등업
        4. 등업 대상자 email 전송
        """
        # 사용자 등급: BASIC, SILVER, GOLD
        # BASIC : 최초 가입
        # SILVER: 가입 후 50회 이상 로그인
        # GOLD: SILVER이면서 30회 이상 추천

        # 등업 대상 []
        upgrade_members:list[MemberDTO] = []

        with DBConnection.get_connection() as conn:

            try:
                # 1. 전체 회원 조회
                members = self.dao.get_all(conn)

                # 2,3. 등업 대상 선정, 등업
                for member in members:

                    # 3. 승급 가능 여부 판단
                    if self.can_upgrade_level(member):
                        # 4. 회원 등급 변경
                        self.upgrade_level(conn,member)
                        #-------------------------------
                        upgrade_members.append(member)
                        #-------------------------------

                conn.commit()

            except Exception:
                conn.rollback()
                raise

        # DB Connection 종류 및 Commit 이후 이메일 발송
        if not upgrade_members:
            print("등급 승급 대상자가 없습니다.")
            return

        try:
            email_sender = EmailSender()
        except Exception as e:
            print("이메일 환경 설정 오류: ", e)
            return

        for member in upgrade_members:
            try:
                result = self.send_upgrade_email(member,email_sender)

                if result == True:
                    print(f'이메일 전송 성공:{member.user_id}')
                else:
                    print(f'이메일 전송 실패:{member.user_id}')
            except Exception as e: 
                print(f'이메일 전송 오류:{member.user_id},{e}')

        


    def do_retrieve(self, search:SearchDTO) -> list[MemberDTO]:
        """회원 목록 페이징

        Args:
            search (SearchDTO): 페이징 + 검색 조건

        Returns:
            list[MemberDTO]:회원 목록 list 
        """

        with DBConnection.get_connection() as conn:
            return self.dao.do_retrieve(conn,search)


    def get_count(self)->int:
        """전체 회원 수 조회

        Returns:
            int: 전체 회원 수
        """

        with DBConnection.get_connection() as conn:
            return self.dao.get_count(conn)

    def do_update(self, member:MemberDTO) -> int:
        """ 회원 단건 수정

        Args:
            member (MemberDTO): 회원 DTO

        Returns:
            int: 수정 건수
        """

        with DBConnection.get_connection() as conn:
            conn.autocommit = False

            try:
                result = self.dao,self.do_update(conn, member)

                conn.commit()

                return result

            except Exception:
                conn.rollback()
                raise


    def do_delete(self,member:MemberDTO) -> int:
        """회원 단건 삭제 

        Args:
            member (MemberDTO): 회원 DTO

        Returns:
            int: 삭제 회원 건수
        """

        with DBConnection.get_connection() as conn:
            conn.autocommit = False
            try:
                result = self.dao.do_delete(conn,member)

                conn.commit()

                return result
                
            except Exception:
                conn.rollback()
                raise


    def do_select_one(self,member:MemberDTO) -> MemberDTO | None:
        """ 회원 단건 조회 """

        with DBConnection.get_connection() as conn:
            return self.dao.do_select_one(conn, member)

    def do_save(self,member:MemberDTO) -> int:
        """ 회원 등록 """

        with DBConnection.get_connection() as conn:
            conn.autocommit = False

            try:
                result = self.dao.do_save(conn,member)

                conn.commit()

                return result
            
            except Exception:
                conn.rollback()
                raise