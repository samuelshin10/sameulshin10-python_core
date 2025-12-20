
from web_Crawling import get_html,check_robot

base_url = 'https://news.naver.com'

check_robot(base_url)
a = input("어떤 section을 원하시나요?")
site_url = f'{base_url}/section/10{a}'
soup = get_html(site_url)

box = soup.find('div',class_='section_component as_section_headline _PERSIST_CONTENT')

s = box.find_all('strong',class_='sa_text_strong')
a = box.find_all('a',class_='sa_text_title _NLOG_IMPRESSION')
p = box.find_all('div',class_='sa_text_press')
filename = 'ch01lab3_file.html'
file = open(filename, 'w')
for a1,a2,a3 in zip(s,a,p):
    s1=f'{a1.text}{a2['href']}{a3.text}'


    file.write(f"<a href = {a2['href']}>{a1.text}</a>"+"<br>")

file.close()