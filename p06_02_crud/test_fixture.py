import pytest


@pytest.fixture
def sample_user():
    user={"name":"민수","role":"member"}

    yield user

    # 테스트 종료 후 필요한 정리 작업 작업 위치
    print("종료 후 필요한 정리 작업")
    user.clear()

def test_user_role(sample_user):
    print('sample_user:', sample_user)
    assert sample_user['role'] == 'member'