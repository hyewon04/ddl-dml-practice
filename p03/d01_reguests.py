import requests

url = "https://news.naver.com/section/105"

try:
    # 1. HTTP 요청
    response = requests.get(url, timeout=10)

    # 2. HTTP 상태 코드
    print("상태 코드:", response.status_code)

    # 3. HTTP 오류 확인
    response.raise_for_status()

    # 4. HTML 데이터 출력
    print("HTML:",response.text)

except requests.exceptions.RequestException as e:
    print("HTTP 요청 오류:", e)