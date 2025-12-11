import requests
import pandas as pd
from bs4 import BeautifulSoup
import sqlite3


url = "https://books.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')
books = soup.select('article.product_pod')

data = []


for book in books:
    name = book.select_one('h3 a')['title']
    price = book.select_one('p.price_color').text
    rating_class = book.select_one('p.star-rating')['class'][1]

    
    data.append({
        'name': name,
        'price': price,
        'rating': rating_class
    })

    
df = pd.DataFrame(data)


df.to_csv('books_output.csv', index=False, encoding="utf-8")


print(df.head())

df.to_excel('books_output.xlsx', index=False)
conn = sqlite3.connect('books_pd.db')
df.to_sql("books_table", conn, if_exists='replace', index=False)
conn.close()
print("Saved to:books_output.csv, books_output.xlsx, books_pd.db")
print(df.head())
