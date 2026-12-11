from db_connection import DBConnection
from member_dao import MemberDAO
from member_dto import MemberDTO
from search_dto import SearchDTO


class MemberService:
    """ 회원 관리 서비스: 데이터 관리 및 비즈니스 로직을 담당 """

    def __init__(self):
        self.dao = MemberDAO()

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