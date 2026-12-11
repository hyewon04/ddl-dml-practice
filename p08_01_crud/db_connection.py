import oracledb


class DBConnection:
    """ 데이터베이스연결 객체 생성 """

    @staticmethod
    def get_connection() -> oracledb.Connection:
        """ 데이터베이스연결 객체 생성 """
        # 1. 데이터 베이스 연결:connection 생성
        conn = oracledb.connect(
            user="....", password="....", dsn="localhost:1521/FREEPDB1"
        )        
        print("# 1. 데이터 베이스 연결: ",conn) 
        return conn


if __name__ == "__main__":
    conn = None
    try:
        # conn = DBConnection.get_connection()
        # print('데이터베이스 연결 성공:', conn)

        with DBConnection.get_connection() as conn:
            print('데이터베이스 연결 성공:', conn)

        print("# 데이터 베이스 연결 종료")

    except oracledb.DatabaseError as e:
        print('데이터베이스 연결 실패:', e)