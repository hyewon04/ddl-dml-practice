import pytest

from db_connection import DBConnection

@pytest.fixture(scope="session", autouse=True)
def conn():
    """ 전체 Connection Pool 관리 """
    print("\n===== Connection Pool 초기화 =====")

    DBConnection.init_pool()

    try:
        yield 

    finally:
        DBConnection.print_pool_status()
        DBConnection.close_pool()
        print("\n===== Connection Pool 종료 =====")