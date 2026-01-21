import requests
from bs4 import BeautifulSoup
import pandas as pd

# 定义爬取豆瓣电影 TOP250 的函数
def get_douban_top250():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    base_url = "https://movie.douban.com/top250"
    movies = []

    for start in range(0, 250, 25):  # 分页爬取
        url = f"{base_url}?start={start}"
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            print(f"Failed to fetch data from {url}")
            continue

        soup = BeautifulSoup(response.text, 'html.parser')  # 这个只是解析一下，到时候好遍历，容易找到内容
        items = soup.find_all('div', class_='item')

        for item in items:
            rank = item.find('em').text.strip()
            title = item.find('span', class_='title').text.strip()
            rating = item.find('span', class_='rating_num').text.strip()
            info = item.find('div', class_='bd').p.text.strip().replace('\n', ' ').replace('  ', ' ')

            # 替换特殊字符
            info = info.replace('\xa0', ' ').replace('\u3000', ' ')

            movies.append({
                'Title': title,
                'Rank': rank,
                'Rating': rating,
                'Info': info
            })

    return movies

# 保存到 CSV 文件（使用 utf-8 编码）
def save_to_csv(data, filename):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False, encoding='utf-8-sig')  # 使用 utf-8 编码

# 主程序
if __name__ == "__main__":
    movies = get_douban_top250()
    save_to_csv(movies, 'douban_top250.csv')
    print("数据已保存到 douban_top250.csv 文件中")