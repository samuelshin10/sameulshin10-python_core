import requests
from bs4 import BeautifulSoup
def get_html(url):
    try:
        resp = requests.get(url,timeout = 10)
        resp.raise_for_status()
        bs_soup = BeautifulSoup(resp.content,'html.parser')
        return bs_soup

    except requests.exceptions.RequestException as e:
        print('requests failed:',e)
        return None

def check_robot(url):
    robots_url = f'{url}/robots.txt'
    try:
        resp = requests.get(robots_url,timeout = 10)
        resp.raise_for_status()
  #      print(resp.text) #Disallow(허용) Disallow:/(금지)
    except requests.exceptions.RequestException as e:
        print('requests failed:',e)
