import requests
from bs4 import BeautifulSoup

def get_html(url):
    resp = requests.get(url,timeout = 10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.content,"html.parser")
    return soup

for x in range(1,11):
    url = f'https://quotes.toscrape.com/page/{x}/'
    html = get_html(url)

    box = html.find_all('div',class_='quote')
    for i in box:
        a = i.find('span',class_='text')
        q = i.find('small',class_='author')
        ts = i.find_all('a',class_='tag')
        print(a.text)
        print(q.text)

        for t in ts:
            print(t.text,end=' ')
        print()