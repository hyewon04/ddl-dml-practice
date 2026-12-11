import oracledb
from member_dto import MemberDTO


class MemberDAO:
    """회원관리 DAO"""

    def get_connection(self) -> oracledb.Connection:
        """ 데이터베이스연결 객체 생성 """
        # 1. 데이터 베이스 연결:connection 생성
        conn = oracledb.connect(
            user="....", password="....", dsn="localhost:1521/FREEPDB1"
        )        
        print("# 1. 데이터 베이스 연결: ",conn) 
        return conn

    def do_select_one(self,member: MemberDTO)->MemberDTO|None:
        """회원 단건 조회
        SELECT USER_ID,
                NAME,
                PASSWORD,
                REG_DT 
        FROM MEMBER
        WHERE USER_ID = :USER_ID  
        """
        
        sql  = """
        SELECT USER_ID,
                NAME,
                PASSWORD,
                TO_CHAR(REG_DT,'YYYY-MM-DD HH24:MI:SS')  REG_DT
        FROM MEMBER
        WHERE USER_ID = :user_id         
        """
        
        conn = None # DB연결
        cursor = None # Cursor
        out_member = None #MemberDTO 
        try:
            # 1. 데이터 베이스 연결:connection 생성
            conn = self.get_connection()
            
            # 2. Cursor 생성
            cursor = conn.cursor();
            print("# 2. Cursor 생성: ",cursor) 
            
            # 3. SQL 실행
            print("# 3. SQL: ",sql)
            cursor.execute(
                sql,
                {
                    "user_id": member.user_id
                }
            ) 
            
            # 4. 결과 조회
            row=cursor.fetchone()
            
            # 4.1 조회결과 : row-> MemberDTO
            if row is not None:
                out_member= MemberDTO(
                    user_id=row[0],
                    name = row[1],
                    password=row[2],
                    reg_dt=row[3]
                ) 
                print("4.1 조회결과 : row-> MemberDTO\n",out_member)
            else:
                print("4.1 조회결과: 조회된 회원이 없습니다.")    
            
        except oracledb.DatabaseError as e:
            print("데이터 베이스 오류:", e)

        finally:
            # 5. Cursor 종료
            if cursor is not None:
                print("# 5. Cursor 종료:", cursor)
                cursor.close()

            # conn 연결 종료
            if conn is not None:
                print("# 6. 연결 종료")
                conn.close()        
                
        return out_member


    def do_save(self, member: MemberDTO) -> int:
        """회원등록"""
        sql = """
                insert into member (
                    user_id,
                    name,
                    password,
                    reg_dt) 
                values( 
                    :user_id,
                    :name,
                    :password,
                    SYSDATE )
        """
        conn = None
        cursor = None
        row_count = 0
        try:
            # 1. 데이터 베이스 연결
            conn = oracledb.connect(
                user="scott", password="pcwk", dsn="localhost:1521/FREEPDB1"
            )

            print("# 1. 데이터 베이스 연결:", conn)
            # 2. Cursor생성
            cursor = conn.cursor()
            print("# 2. Cursor 생성 cursor:", cursor)

            # 3. SQL 실행
            cursor.execute(
                sql,
                {
                    "user_id": member.user_id,
                    "name": member.name,
                    "password": member.password,
                },
            )
            row_count = cursor.rowcount
            print("# 3. 처리 건수cursor.rowcount:", row_count)

            # 4. 트랜잭션 확정
            conn.commit()

            print("# 4 commit")

        except oracledb.DatabaseError as e:
            print("데이터 베이스 오류:", e)
            if conn is not None:
                conn.rollback()
                print("rollback")
        finally:
            # 5. Cursor 종료
            if cursor is not None:
                print("# 5. Cursor 종료:", cursor)
                cursor.close()

            # conn 연결 종료
            if conn is not None:
                print("# 6. 연결 종료")
                conn.close()

        return row_count


if __name__ == "__main__":
    print("MemberDAO")
    dao = MemberDAO()

    member = MemberDTO(user_id="user01", name="홍길동", password="4321a", reg_dt="")

    # 1. 회원등록
    result=dao.do_save(member)
    
    if result == 1:
        print("단건 등록 성공")
    else:
        print("단건 등록 실패!")

    # 2. 회원 단건 조회
    out_member=dao.do_select_one(member)
    
    if out_member is not None:
        print("회원 조회 성공:",out_member)
    else:
        print("회원 조회 실패 member:",member)   
