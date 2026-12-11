from dataclasses import dataclass


@dataclass
class DTO:
    """
    공통 DTO
    """
    no:int  = 0  # 번호
    total_cnt:int = 0    # 총 글수