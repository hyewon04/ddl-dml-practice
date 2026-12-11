from bs4 import BeautifulSoup

html="""
<html>
    <head>
        <title>Python 크롤링</title>
    </head>
    <body>
        <h1>웹 크롤링 실습</h1>
        <p class="content">python으로 데이터를 수집합니다.</p>
    </body>
</html>
"""

# 1. HTML 파싱
soup = BeautifulSoup(html, "html.parser")

# 2. title 태그 조회
print("title:",soup.title.get_text())

# 3. h1 태그 조회
print("h1:", soup.h1.get_text())

# 4. p 태그 조회
print("p:", soup.p.get_text())