import pytest

from db_connection import DBConnection

@pytest.fixture(scope="function")
def conn():
    """ 테스트용 데이터베이스 Connection """
    print("\n===== Connection 생성 ======")

    with DBConnection.get_connection() as connection:
        try:
            yield connection

        finally:
            connection.rollback()
            print("\n===== Transaction Rollback =====")

    print("===== Connection 종료 ======")