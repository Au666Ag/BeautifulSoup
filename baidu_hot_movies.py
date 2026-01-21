import requests
from bs4 import BeautifulSoup
import pandas as pd

# 目标网址
url = "https://top.baidu.com/board?platform=pc&tab=movie&tag="

# 伪装头——抄一份浏览器的身份
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Referer": "https://top.baidu.com/",
}

# 发送请求
response = requests.get(url, headers=headers)
response.encoding = 'utf-8'  # 确保使用正确的编码，通常网页是utf-8编码

# 解析网页
soup = BeautifulSoup(response.text, 'html.parser')  # 这个只是解析一下，到时候好遍历，容易找到内容

# 找到电影列表的容器
movie_containers = soup.find_all('div', class_='category-wrap_iQLoo')

# 初始化列表，用于存储电影信息
movies = []

# 遍历电影列表
for container in movie_containers:
    # 提取电影名称
    title = container.find('div', class_='c-single-text-ellipsis')
    title = title.text.strip() if title else "N/A"

    # 提取热度
    hot = container.find('div', class_='hot-index_1Bl1a')
    hot = hot.text.strip() if hot else "N/A"

    # 提取演员和类型
    rows = container.find_all('div', class_='intro_1l0wp')
    if len(rows) >= 2:
        # 假设类型信息在第一个c-row中
        genre = rows[0].text.strip() if rows[0] else "N/A"
        # 假设演员信息在第二个c-row中
        actors = rows[1].text.strip() if rows[1] else "N/A"
    else:
        # 如果没有足够的c-row，设置默认值
        genre = "N/A"
        actors = "N/A"

    # 将电影信息存储为字典
    movie_info = {
        '电影名称': title,
        '热度': hot,
        '演员': actors,
        '类型': genre
    }
    movies.append(movie_info)

# 将电影信息保存到CSV文件中
df = pd.DataFrame(movies)
df.to_csv('baidu_hot_movies.csv', index=False, encoding='utf-8-sig')  # 使用utf-8-sig编码

print("电影信息已保存到CSV文件中。")