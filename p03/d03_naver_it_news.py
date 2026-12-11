import requests
from bs4 import BeautifulSoup
from requests.exceptions import ConnectionError


def naver_it_news():
    # print("naver_it_news()")
    url = "https://news.naver.com/section/105"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            print("접속 성공")

            html = response.text
            #print('html:\n',html)

            bs = BeautifulSoup(html, 'html.parser')

            # 뉴스 제목 가져오기 : strong.sa_text_strong
            new_titles = bs.select('strong.sa_text_strong')
            print(f'new_titles:{len(new_titles)}')

            # for title in new_titles:
            #     print(f'뉴스 제목:{title.text},')

            # 뉴스 상세 링크: div.sa_text sa_text_title
            news_links = bs.select('div.sa_text a.sa_text_title')

            # for link in news_links:
            #     print(f'news_링크:{link['href']}')

            # 뉴스 제목, link
            for title, link in zip(new_titles,news_links):
                print(f'{title.text}->{link['href']}')


        else:
            print("접속 실패")

    except ConnectionError as e:
        print("-"*80)
        print("ConnectionError")
        print("-"*80)
    else:
        print("="*80)
        print("정상 종료!")
        print("="*80)




def main():
    naver_it_news()


if __name__ == "__main__":
    main()


