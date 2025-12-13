import requests
from bs4 import BeautifulSoup

def get_html(url):
    resp = requests.get(url,timeout = 10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.content,'html.parser')
    return soup

url = 'https://quotes.toscrape.com/'
#HTML 불러오기
html = get_html(url)

#첫번째 명언 박스선택
quote = html.find('div',class_='quote')
text = quote.find('span',class_='text')
author = quote.find('small',class_='author')
tags = quote.find_all('a',class_='tag')

box = html.find_all('div',class_='quote')

#print(text.get_text())
#print(author.get_text())
# t.get_text() = t.text
a_3 = box[2].find('small',class_='author')
t_3 = box[2].find('span',class_='text')
ta_3 =box[2].find_all('a',class_="tag")
#print(t_3.get_text())
#print(a_3.get_text())
for x in box:
    a= (x.find("small",class_='author'))
    q=(x.find('span',class_='text'))
    print(a.text)
    print(q.text)
    t = (x.find_all('a',class_='tag'))
    for ts in t:
        print(ts.text,end=' ')

