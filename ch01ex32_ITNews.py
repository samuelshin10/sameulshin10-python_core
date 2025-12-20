import requests
from bs4 import BeautifulSoup
from web_Crawling import get_html,check_robot

base_url = 'https://news.naver.com'

#1단계: 크롤링 허용 여부 확인
check_robot(base_url)

#2단계: IT/과학 뉴스 섹션 접근
a = input("어떤 section을 원하시나요?")
site_url = f'{base_url}/section/105'
soup = get_html(site_url)

#3단계 기사 블록 탐색
box = soup.find('div',class_='section_article as_headline _TEMPLATE')
#print(box)

#4단계 기사 제목, 링크, 언론사 추출
n = box.find_all('strong',class_='sa_text_strong')
l = box.find_all('a',class_='sa_text_title _NLOG_IMPRESSION')
p = box.find_all('div',class_='sa_text_press')
for a1,a2,a3 in zip(n,l,p):
    print(a1.text,a2['href'],a3.text)

