"""Парсер заголовков статей с rbc.ru
    Программа должна зайти на сайт, пройтись по заголовкам в html и сохранить их в списке,
    после нужно вывести список в консоль
    
    Stack - http запросы: requests, """
import requests
from bs4 import BeautifulSoup

url = 'https://www.rbc.ru/'
try:
    req = requests.get(url=url)
    req.raise_for_status()
    html = req.text
    html_parsed = BeautifulSoup(html, 'html.parser')
    news_list = []
    for element in html_parsed.find_all("span", class_="news-line-title"):
        news_list.append(element)
    print(news_list)


except:
    print("Ошибка")
