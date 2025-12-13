import requests
from bs4 import BeautifulSoup

def get_html(url):
    resp = requests.get(url,timeout = 10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.content,'html.parser')
    return soup

url = 'https://quotes.toscrape.com/'

html = get_html(url)

box = html.find_all('div',class_='quote')
for x in box:
    q = x.find('span',class_='text')
    a = x.find('small',class_='author')
    ts = x.find_all('a',class_='tag')
    print(q.text)
    print(a.text)
    for t in ts:
        print(t.text,end=' ')
    print()

