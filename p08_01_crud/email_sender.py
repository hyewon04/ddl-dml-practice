import os
import smtplib
import ssl
from email.message import EmailMessage

from dotenv import load_dotenv


class EmailSender:
    """ 공통 이메일 전송 클래스 """

    def __init__(self):
        load_dotenv()

        self.smtp_host = os.getenv("SMTP_HOST", 'smtp.gmail.com')
        self.smtp_port = int(os.getenv("SMTP_PORT", "465"))
        self.smtp_user = os.getenv("SMTP_USER")
        self.smtp_password = os.getenv("SMTP_PASSWORD")
        
        print('self.smtp_host', os.getenv("SMTP_HOST")) # 테스트용 코드(정상 작동)
        print('self.smtp_port', os.getenv("SMTP_PORT"))
        print('self.smtp_user', os.getenv("SMTP_USER"))

        if not self.smtp_user or not self.smtp_password:
            raise ValueError('이메일 계정 정보를 확인 하세요.')

    def get_connection(self) -> smtplib.SMTP_SSL:
        """ SMTP 서버 연결 """
        return smtplib.SMTP_SSL(
            self.smtp_host,
            self.smtp_port,
            context = ssl.create_default_context(),
            timeout = 10
        )

    def send_email(self, receiver:str, subject:str, content:str) -> bool:
        """ 이메일 전송

        Args:
            receiver (str): 받는 사람 email
            subject (str): 제목
            content (str): 내용

        Returns:
            bool: True/False
        """

        # 이메일 메세지 생성
        message = EmailMessage()

        message['From'] = self.smtp_user
        message['To'] = receiver
        message['Subject'] = subject
        message.set_content(content)

        try: 
            with self.get_connection() as smtp:
                print("# 1. SMTP 서버 연결 성공")

                # SMTP 인증
                smtp.login(self.smtp_user,self.smtp_password)
                print("# 2. 로그인 성공")

                # 7. 이메일 전송
                smtp.send_message(message)
                print("# 3. 이메일 전송 성공")
             
            return True
        
        except smtplib.SMTPException as e:
            print('SMTP 오류:', e)
        except OSError as e:
            print('네트워크 연결 오류:', e)

        return False

if __name__ == "__main__":
    email_sender = EmailSender()

    email_sender.send_email(
        receiver="lovebab@gmail.com",
        subject="python 이메일 전송 테스트",
        content = """
            안녕하세여...

            다시 갈게여..
        """
    )