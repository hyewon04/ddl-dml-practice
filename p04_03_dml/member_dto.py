from dataclasses import dataclass

from dto import DTO


@dataclass
class MemberDTO(DTO):
    """회원정보 전달 객체
    @dataclass : __init__(), __repr__()등을 자동으로 생성
    """

    user_id: str
    name: str
    password: str | None
    reg_dt: str | None


if __name__ == "__main__":
    member = MemberDTO(
        user_id="user01", name="홍길동", password="4321a", reg_dt="2026/11/25",
        no=1, total_cnt=1004
    )
    print("member:", member)
    print(member.user_id)
    print(member.no)
    print(member.total_cnt)
