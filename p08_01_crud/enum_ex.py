from enum import Enum


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3 




if __name__ == "__main__":
    color = Color.BLUE

    print(color.name)
    print(color.value)