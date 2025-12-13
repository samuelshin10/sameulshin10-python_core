import requests
from bs4 import BeautifulSoup
url = 'https://quotes.toscrape.com/'
resp = requests.get(url)
#print(resp)
def get_html(url):
    resp = requests.get(url,timeout = 10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.content,"html.parser")
    return soup

#print(resp.content)

#soup = BeautifulSoup(resp.content,"html.parser")
#print(soup)

html = get_html(url)
box = html.find('div',class_='quote')
#print(box)
text = box.find('span',class_='text')
author = box.find('small',class_='author')
tags = box.find_all('a',class_= 'tag')
for t in tags:
    print(t.text)
    #print(text.get_text())
#print(author.get_text())

