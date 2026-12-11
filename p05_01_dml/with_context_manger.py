class RessourceManger:

    def __enter__(self):
        print("# 1 자원 사용 시작")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("# 3 자원 정리 완료")
        return False

if __name__ == "__main__":
    with RessourceManger() as resource:
        print("# 2 자원 사용중")