import os

from dotenv import load_dotenv

from email_sender import EmailSender
from dummy_email_sender import DummyEmailSender

def get_email_sender() -> EmailSender:
    """실행 환경에 따라 이메일 전송 객체 생성
    Returns:
        EmailSender: EmailSender/DummyEmailSender
    """

    print("*****get_email_sender()*****")
    app_env = os.getenv('APP_ENV').strip().lower()

    print('app_env:',app_env)

    if app_env == 'product':
        print("운영환경: EmailSender")
        return EmailSender()
    elif app_env == 'development':
        print("개발환경: DummyEmailSender")
        return DummyEmailSender()
    else:
        print("개발환경/운영환경: development/product")
        return ValueError(f"지원하지 않는 실행 환경:{app_env}")


if __name__ == "__main__":
    get_email_sender()