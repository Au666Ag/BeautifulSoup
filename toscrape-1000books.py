# 导入库
from itertools import zip_longest
import requests
from bs4 import BeautifulSoup

# 伪装头
headers = {
    'User-Agent':
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:145.0) Gecko/20100101 Firefox/145.0'
}

books_name = []
books_money = []
books_rating = []

for i in range(1, 51, 1):
    # 构造网址
    url = f"https://books.toscrape.com/catalogue/page-{i}.html"

    # 发送请求
    response = requests.get(url, headers=headers)
    response.encoding = "utf-8"
    if response.status_code != 200:  # 判断状态码
        print(f"https://books.toscrape.com/catalogue/page-{i}.html 请求失败")
        continue


    # 解析网页
    soup = BeautifulSoup(response.text, 'lxml')

    # 遍历每部书籍并定位所需信息位置
    money = soup.select("article:nth-child(1) > div:nth-child(4) > p:nth-child(1)")  # 价格
    name = soup.select("article:nth-child(1) > h3:nth-child(3) > a:nth-child(1)")  # 书名
    rating = soup.select("article:nth-child(1) > p:nth-child(2)")  # 评级

    for book in money:
        books_money.append(book.string)
    for book in name:
        books_name.append(book['title'])
    for book in rating:
        books_rating.append(book['class'][1])
for item1,item2,item3 in zip_longest(books_name, books_money, books_rating, fillvalue=''):
    print(f'{item1}\t{item2}\t{item3}')





