# 导入库
import pandas as pd
import requests
from bs4 import BeautifulSoup



# 伪装头
headers = {
    'User-Agent':
	'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:145.0) Gecko/20100101 Firefox/145.0'
}

books = []


def get_toscrape_1000books():
    for i in range(1, 51, 1):
        # 构造网址
        url = f"https://books.toscrape.com/catalogue/page-{i}.html"

        # 发送请求
        response = requests.get(url,headers=headers)
        response.encoding = "utf-8"
        if response.status_code != 200:# 判断状态码
            print(f"https://books.toscrape.com/catalogue/page-{i}.html 请求失败")
            continue

        # 解析网页
        soup = BeautifulSoup(response.text,'lxml')

        # 先找到存放所有书籍的容器
        containers = soup.select("li.col-xs-6")

        # 遍历每部书籍并定位所需信息位置
        for container in containers:
            # money\name\rating是由一个元素（也可以是多个）组成的列表
            money = container.select("article:nth-child(1) > div:nth-child(4) > p:nth-child(1)")  # 价格
            name = container.select(" article:nth-child(1) > h3:nth-child(3) > a:nth-child(1)")  # 书名
            rating = container.select(" article:nth-child(1) > p:nth-child(2)")  # 评级
            # 获取目标信息
            if money and name and rating:
                book = {
                    "价格": money[0].string,
                    "书籍": name[0]["title"],
                    "评级": rating[0]["class"][1]
                }
                books.append(book)
                print(books)
    return books

# 保存到 CSV 文件
def save_to_csv(data, filename):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False, encoding='utf-8-sig')  # 使用 utf-8 编码
# 主程序
if __name__ == "__main__":
    books = get_toscrape_1000books()
    save_to_csv(books, 'toscrape1000.csv')
    print("数据已保存到 toscrape1000.csv 文件中")