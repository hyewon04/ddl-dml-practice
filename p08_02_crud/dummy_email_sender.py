from email_sender import EmailSender


class DummyEmailSender(EmailSender):
    """개발 환경 전용 이메일 전송 클래스

    Args:
        EmailSender (_type_): 공통 이메일 전송 클래스
    """

    def __init__(self):
        # SMTP 환경 설정 읽기를 수행하지 않는다. 
        pass

    def send_email(self, receiver:str, subject:str, content:str) -> bool:
        """ 이메일 전송

        Args:
            receiver (str): 받는 사람 email
            subject (str): 제목
            content (str): 내용

        Returns:
            bool: True/False
        """

        print("[개발 환경] 이메일 전송 생략")
        print(f"제목:{subject}")

        return False
