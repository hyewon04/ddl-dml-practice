import oracledb

conn = None

try:
    # 1. 데이터 베이스 연결
    conn = oracledb.connect(
        user = '....', # 표시x
        password = '....',# 표시x
        dsn = 'localhost:1521/FREEPDB1'
    )
    print('# 1. 데이터 베이트 연결:', conn)


    # 2. Cursor 생성
    cursor= conn.cursor()
    print('# 2. Cursor 생성 cursor:', cursor)


    # 3. SQL 실행
    sql = """
        SELECT SYSDATE
          FROM dual
          """
    cursor.execute(sql)
    print('# 3. SQL 실행 SQL:\n', sql)


    # 4. 결과 조회
    row = cursor.fetchone()
    print('# 4. 결과 조회 row:', row[0])

    # 5. Cursor 종료
    cursor.close()
    print("# 5. Cursor 종료:", cursor)


except oracledb.DatabaseError as e:
    print("데이터 베이스 오류:", e)
finally:
    # 6. 연결 종료
    if conn is not None:
        print('# 6. 연결 종료')
        conn.close()