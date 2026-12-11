import oracledb
from db_connection import DBConnection
from member_dto import MemberDTO
from search_dto import SearchDTO
from user_grade import UserGrade

# 세로 편집: alt + shift + 방향키 
# 메서드 목록: ctrl+shif+o

class MemberDAO:
    """회원관리 DAO"""

    def set_rowfactory(self,cursor):
        """ 컬럼명 추출, Tuple -> Dictionary 변환 """
        # 컬럼 메타데이터: 컬럼명 추출
        columns = [column[0].lower() for column in cursor.description]

        # tuple -> dictionary 변환
        cursor.rowfactory = lambda *args:dict(zip(columns,args))


    def save_all(self,save_count:int) -> int:
        """ row_count만큼 데이터 생성 """
        sql="""
            INSERT INTO MEMBER
            select 'user'||level as user_id,
                '이상무'||level as name,
                '4321a'as password,
                TRUNC(DBMS_RANDOM.VALUE(0,101)) login,
                TRUNC(DBMS_RANDOM.VALUE(0,61) )recommend,
                DECODE(MOD(LEVEL,3),0,10,
                                    1,20,
                                    2,30)as grade,
                'jame'|| LEVEL || '@naver.com' as email,
                SYSDATE +1 - (level/60*60) as reg_dt
            from dual 
            connect by level <= :save_count
        """

        row_count = 0

        with DBConnection.get_connection() as conn:
            try:
                with conn.cursor() as cursor:
                    print("# 2. Cursor 생성: ",cursor) 
                    print("# 3. SQL: ",sql)
                    print("# 3.1 save_count:", save_count)

                    cursor.execute(sql,{"save_count":save_count})

                    row_count = cursor.rowcount
                    print("# 3.2 처리건수 :", row_count)

                    conn.commit()

            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                if conn is not None:
                    conn.rollback()
                raise

        return row_count

    def delete_all(self) -> int:
        """ 회원 전체 삭제
            return : int
        """
        sql  = """
            DELETE FROM member
        """

        row_count = 0

        with DBConnection.get_connection() as conn:
            try:
                # # 1. 데이터 베이스 연결
                # # 2. Cursor 생성

                with conn.cursor() as cursor:

                    print("# 2. Cursor 생성: ",cursor) 

                    print("# 3. SQL: ",sql)

                    # 3. sql 실행
                    cursor.execute(sql)

                    row_count=cursor.rowcount
                    print("# 3. 처리건수 확인:", row_count)

                    # 4 트랜잭션 확정
                    conn.commit()
                    print("# 4. commit")

            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                if conn is not None:
                    conn.rollback()
                raise

        return row_count

    def do_retrieve(self, search:SearchDTO) -> list[MemberDTO]:
        """ 회원 목록 체이징 """

        # 회원 목록 리스트
        members:list[MemberDTO] = []

        # 페이징 파라미터 검증
        if search.page_no < 1 or search.page_size < 1:
            raise ValueError("페이지 변화와 크기는 1이상이어야 합니다. ")

        # 바인딩 변수 할당
        params = {
            "page_size":search.page_size,
            "page_no": search.page_no
        }

        # 동적 where 조건 생성
        where_sql = ""

        search_word = search.search_word # 검색어

        if search.search_div not in ("","10", "20"):
            raise ValueError("잘못된 검색 구분입니다.")

        if search_word:

            # 아이디 검색
            if search.search_div == "10":
                where_sql = """
                    WHERE user_id LIKE :search_word
                """
                params["search_word"] = search_word + "%"

            # 이름 검색
            elif search.search_div == "20":
                where_sql = """
                    WHERE name LIKE :search_word
                """
                params["search_word"] = search_word + "%"

            

        sql = f"""
            SELECT A.*,
                B.*
            FROM(
                SELECT TT1.RNUM NO,
                        TT1.user_id,
                        TT1.name,
                        TT1.password,
                        TT1.login,
                        TT1.recommend,
                        TT1.grade,
                        TT1.email,
                        -- 당일이면 시:분, 그렇지 않으면 년/월/일
                        DECODE(TO_CHAR(SYSDATE,'YYYYMMDD'), TO_CHAR(tt1.reg_dt,'YYYYMMDD'),
                                                            TO_CHAR(tt1.reg_dt,'HH24:MI'),
                                                            TO_CHAR(tt1.reg_dt,'YYYY/MM/DD')) as reg_dt 
                FROM(
                    SELECT ROWNUM AS RNUM, T1.*
                        FROM (
                        SELECT *
                          FROM MEMBER
                          {where_sql}
                        ORDER BY reg_dt DESC
                        )T1
                    WHERE ROWNUM <= :page_size * (:page_no -1) + :page_size
                ) TT1
                WHERE RNUM >= :page_size * (:page_no -1) +1
            )A CROSS JOIN (
                SELECT COUNT(*) total_cnt
                FROM MEMBER
                {where_sql}
            )B
        """


        # 1. 데이터베이스 연결
        with DBConnection.get_connection() as conn:
            try:
                # 2. Cursor 생성
                with conn.cursor() as cursor:
                    print("# 1. SQL:\n",sql)
                    print("# 2. Param:",params)
                    #3. SQL 실행
                    cursor.execute(sql,params)
                    

                    self.set_rowfactory(cursor)

                    #4. 조회결과
                    rows = cursor.fetchall()

                    # 4.1 MemberDTO 변환

                    # 리스트 내포로 단순화한 버전 
                    # member = [MemberDTO(**row) for row in rows] <- 한줄 식 
                    
                    # 아래 처럼 하는게 이해하기 쉬움
                    for row in rows:
                        print("row:", row)

                        member = MemberDTO(
                            no=row['no'],
                            user_id=row['user_id'],
                            name=row['name'],
                            password=row['password'],
                            login=row['login'],
                            recommend=row['recommend'],
                            grade=UserGrade.from_code(row['grade']),
                            email=row['email'],
                            reg_dt=row['reg_dt'],
                            total_cnt=row['total_cnt']
                        )         
                        members.append(member)   

                    print("# 4. 조회건수: ",len(members))               

            except oracledb.Error as e:
                print('데이터 베이스 오류:',e)
                raise
        return members


    def get_all(self) -> list[MemberDTO]:
        """ 전체 회원 조회 """
        sql = """
            SELECT user_id,
                   name,
                   password,
                   login,    
                   recommend,
                   grade,    
                   email,
                   TO_CHAR(reg_dt, 'YYYY/MM/DD HH24:MI:SS') reg_dt
              FROM member
             ORDER BY user_id
        """

        members: list[MemberDTO] = []

        # 1. 데이터 베이스 연결:connection 생성
        with DBConnection.get_connection() as conn:
            try:
                # 2. Cursor 생성
                with conn.cursor() as cursor:
                    print("# 1. conn:", conn)
                    print("# 2. Cursor 생성 cursor:", cursor)
                    print("# 3. SQL: ",sql)

                    # 3. sql 실행
                    cursor.execute(sql)

                    self.set_rowfactory(cursor)

                    # 4. 전체 결과 조회
                    rows=cursor.fetchall()

                    # 4.1 조회결과를 MemberDTO 변환 
                    for row in rows:
                        member = MemberDTO(
                            #no=row['no'],
                            no=0,
                            user_id=row['user_id'],
                            name=row['name'],
                            password=row['password'],
                            login=row['login'],
                            recommend=row['recommend'],
                            grade=UserGrade.from_code(row['grade']),
                            email=row['email'],
                            reg_dt=row['reg_dt'],
                            total_cnt=0
                            #total_cnt=row['total_cnt']
                        )        
                        # 리스트에 추가
                        members.append(member)

                    # 4.2 조회건수
                    print(f'조회건수:{len(members)}')
                    
            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                raise 

        return members

    # 전체 회원 수 조회
    def get_count(self) -> int:
        """ 전체 회원 수 조회 """
        sql = """
            SELECT COUNT(*) CNT 
            FROM MEMBER
        """

        count = 0

        # 1. 데이터 베이스 연결:connection 생성
        with DBConnection.get_connection() as conn:
            try:
                # 2. Cursor 생성
                with conn.cursor() as cursor:
                    print("# 1. conn:", conn)
                    print("# 2. Cursor 생성 cursor:", cursor)
                    print("# 3. SQL: ",sql)
                    # 3. SQL 실행
                    cursor.execute(
                        sql
                    ) 
                    # 4. 결과조회: 단건조회
                    row = cursor.fetchone()
                    if row is not None:
                        count = row [0]
                    print("# 4. 전체회원수:", count)

            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                raise
            
        return count

    # 회원 수정
    def do_update(self, member:MemberDTO)->int:
        """ 회원 수정 """
        sql = """
            update member
            set
                name = :name
            ,password = :password
            ,login = :login
            ,recommend = :recommend
            ,grade = :grade
            ,email = :email
            ,reg_dt = SYSDATE
            where user_id = :user_id
        """
        row_count = 0

        with DBConnection.get_connection() as conn:

            try:
                # 1. 데이터 베이스 연결:connection 생성
                #  # 2. Cursor 생성
                with conn.cursor() as cursor:
                    print("# 2. Cursor 생성 cursor:", cursor)
                    print("# 3. SQL: ",sql)
                    print("# 3.1 Param member:", member)
                
                    # 3. SQL 실행
                    cursor.execute(
                        sql,
                        {
                            "user_id": member.user_id,
                            "name": member.name,
                            "password": member.password,
                            "login": member.login,
                            "recommend": member.recommend,
                            "grade": member.grade.code,
                            "email": member.email
                        }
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
                
        return row_count
    

    # 단건 삭제
    def do_delete(self, member:MemberDTO)->int:
        """ 회원 단건 삭제 """

        sql  = """
        DELETE FROM member
        WHERE user_id = :user_id
        """

        row_count = 0

        with DBConnection.get_connection() as conn:
            try:
                # # 1. 데이터 베이스 연결
                # # 2. Cursor 생성

                with conn.cursor() as cursor:

                    print("# 2. Cursor 생성: ",cursor) 

                    print("# 3. SQL: ",sql)
                    print("# 3.1 Param meber:", member)

                    # 3. sql 실행
                    cursor.execute(
                        sql,
                        {
                            "user_id": member.user_id
                        }
                    )

                    row_count=cursor.rowcount
                    print("# 3. 처리건수 확인:", row_count)

                    # 4 트랜잭션 확정
                    conn.commit()
                    print("# 4. commit")

            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                if conn is not None:
                    conn.rollback()
                raise

        return row_count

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
            select user_id,
                name,
                password,
                login,
                recommend,
                grade,
                email,
                TO_CHAR(reg_dt,'YYYY-MM-DD HH24:MI:SS') reg_dt
            from member
            where user_id = :user_id       
        """
        
        out_member = None #MemberDTO 

        with DBConnection.get_connection() as conn:

            try:
                # 1. 데이터 베이스 연결:connection 생성
                #  # 2. Cursor 생성
                with conn.cursor() as cursor:

                    # 3. SQL 실행
                    print("# 3. SQL: ",sql)
                    cursor.execute(sql,{"user_id": member.user_id}) 

                    self.set_rowfactory(cursor)

                    # 4. 결과 조회
                    row=cursor.fetchone()
                    print("조회 결과:", row)

                    if row is None:
                        return None

                    # 4.1 조회결과 : row-> MemberDTO
                    out_member= MemberDTO(
                            user_id=row['user_id'],
                            name = row['name'],
                            password=row['password'],
                            login=row['login'],
                            recommend=row['recommend'],
                            grade=UserGrade.from_code(row['grade']),
                            email=row['email'],
                            reg_dt=row['reg_dt']
                        ) 
                    print("4.1 조회결과 : row-> MemberDTO\n",out_member)
                    
                
            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                raise 
                
        return out_member


    def do_save(self, member: MemberDTO) -> int:
        """회원등록"""
        sql = """
                insert into member (
                user_id,
                name,
                password,
                login,
                recommend,
                grade,
                email,
                reg_dt
                ) values
                ( :user_id,
                  :name,
                  :password,
                  :login,
                  :recommend,
                  :grade,
                  :email,
                  SYSDATE )
        """

        row_count = 0

        with DBConnection.get_connection() as conn:

            try:
                # 1. 데이터 베이스 연결
                # 2. Cursor생성
                with conn.cursor() as cursor:
                    
                    cursor = conn.cursor()
                    print("# 2. Cursor 생성 cursor:", cursor)

                    # 3. SQL 실행
                    cursor.execute(
                        sql,
                        {
                            "user_id": member.user_id,
                            "name": member.name,
                            "password": member.password,
                            "login": member.login,
                            "recommend": member.recommend,
                            "grade": member.grade.code,
                            "email": member.email
                        },
                    )
                    row_count = cursor.rowcount
                    print("# 3. 처리 건수cursor.rowcount:", row_count)

                    # 4. 트랜잭션 확정
                    conn.commit()

                    print("# 4 commit")

            except oracledb.Error as e:
                print("데이터 베이스 오류:", e)
                if conn is not None:
                    conn.rollback()
                    print("rollback")

                raise

        return row_count


if __name__ == "__main__":
    print("MemberDAO")
    dao = MemberDAO()

    member = MemberDTO(no=1,total_cnt=1004,user_id="user01", name="홍길동", password="4321a", reg_dt="")

    search = SearchDTO(page_no=1, page_size=10, search_div="10", search_word="user1")

    # do_retreive()
    members = dao.do_retrieve(search)
    for member in members:
        print(member)

    # # 0. 회원 삭제
    # result = dao.do_delete(member)
    # if result == 1:
    #     print("단건 삭제 성공") 
    # else:
    #     print("단건 삭제 실패")

    # # 1. 회원등록
    # result=dao.do_save(member)
    
    # if result == 1:
    #     print("단건 등록 성공")
    # else:
    #     print("단건 등록 실패!")

    # # 2. 회원 단건 조회
    # out_member=dao.do_select_one(member)
    
    # if out_member is not None:
    #     print("회원 조회 성공:",out_member)
    # else:
    #     print("회원 조회 실패 member:",member)   