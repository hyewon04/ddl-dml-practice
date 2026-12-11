import os

import oracledb
from dotenv import load_dotenv

load_dotenv()

class DBConnection:
    """ 데이터베이스연결 Connection Pool 관리 클래스 """

    # 클래스 변수 
    _pool : oracledb.ConnectionPool | None = None

    @classmethod
    def init_pool(cls) -> None:
        """ Connection Pool 생성 """

        # 이미 생성된 Pool이 있으면 재사용
        if cls._pool is not None:
            return
        
        db_user = os.getenv('DB_USER')
        db_password = os.getenv('DB_PASSWORD')
        db_dsn = os.getenv('DB_DSN')

        if not all ([db_user,db_password,db_dsn]):
            raise ValueError("데이터베이스 접속 정보를 확인하세요.")

        cls._pool = oracledb.create_pool(
            user = db_user,
            password = db_password,
            dsn = db_dsn,

            min = int(os.getenv('DB_POOL_MIN',"2")),
            max = int(os.getenv('DB_POOL_MAX',"10")),
            increment = int(os.getenv('DB_POOL_INCREMENT',"1")),
            timeout = int(os.getenv('DB_POOL_TIMEOUT',"60")),
            wait_timeout = int(os.getenv('DB_POOL_WAIT_TIMEOUT',"5000")),
            getmode=oracledb.POOL_GETMODE_TIMEDWAIT
        )
        print("# Connection Pool 생성 완료")



    @classmethod
    def get_connection(cls) -> oracledb.Connection:
        """ Connection Pool에서 연결 객체 획득

        Returns:
            oracledb.Connection: Connection
        """
        if cls._pool is None:
            raise RuntimeError("Connection Pool이 초기화되지 않았습니다.")
        
        conn = cls._pool.acquire()
        print("# 데이터 베이스 연결 획득:", conn)

        return conn 

    @classmethod
    def close_pool(cls) -> None:
        """ Connection Pool 종료 """

        if cls._pool is not None:
            cls._pool.close()
            cls._pool = None
            print('Connection Pool 종료')

    @classmethod
    def print_pool_status(cls) -> None:
        """ Connection Pool 상태 출력 """

        if cls._pool is None:
            print('Connection Pool이 생성되지 않았습니다.')
            return
        
        print("┌──────────────────────────────────────┐")
        print("| Connection Pool                      |")
        print("└──────────────────────────────────────┘")

        print(" 최소 연결 객체 수:", cls._pool.min)
        print(" 최대 연결 객체 수:", cls._pool.max)
        print(" 생성된 연결 수:", cls._pool.opened)
        print(" 사용중인 연결 수:", cls._pool.busy)
        print(" 사용 가능한 연결 수:", 
              cls._pool.opened - cls._pool.busy)
        print("────────────────────────────────────────")


if __name__ == "__main__":

    try:
        # 1. Connection Pool 생성
        DBConnection.init_pool()

        DBConnection.print_pool_status()

        # 2. 연결 객체 획득
        with DBConnection.get_connection() as conn:
            print("데이터베이스 연결 성공:", conn)

            DBConnection.print_pool_status()

            # 3. SQL 실행
            with conn.cursor() as cursor:
                cursor.execute("""
                                SELECT user, sysdate
                                  FROM dual  
                                """)
                row = cursor.fetchone()

                print("row[0]:", row[0])
                print("row[0]:", row[1])

        # 4. 연결 객체 반환
        print("데이터베이스 연결 객체 반환")
        DBConnection.print_pool_status()

    except oracledb.DatabaseError as e:
        print('데이터베이스 연결 실패:', e)
    finally:
        # 5. Connection Poo; 종료
        DBConnection.close_pool()