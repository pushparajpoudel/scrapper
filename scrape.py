# python -m pip install requests
# => get data from web (html, json, xml)
# python -m pip install beautifulsoup4
# => parse html


# install git
# go to git bash
# git config --global user.name "Pushpa Raj Poudel"
# git config --global user.email "pushpa.poudel3@gmail.com"

# git init
# git status => if you want to check whare are the status of files
#d git  diff => if you wan to check what are the chanes
# git add .
#d gti commit -m "your message"
# create repository in githum
# copy paste git code from github



import json
import requests
from bs4 import BeautifulSoup


url = "http://books.toscrape.com/"


def scrape_books(url):
    response =requests.get(url)
    if response.status_code !=200:
        print ("Failed to fetch the page.")
        return
    # print (response.status_code) 
    response.encoding=response.apparent_encoding  # For special character like $...etc
    # print(response.text)
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.find_all("article",class_="product_pod")
    all_books=[]
    
    for book in books:
        title= book.h3.a['title']
        # print(title)
        price_text= book.find("p",class_="price_color").text
        currency=price_text[0]
        price=float(price_text[1:])
        # print(title, currency,price)
        all_books.append(
            {
                "title": title,
                "currency": currency,
                "price": price,
                
            }
        )
    # print(all_books)    
    
    return all_books    # print(price_text)
    return all_books
books=scrape_books(url)

with open("books.json","w", encoding ="utf-8") as f:
    
    json.dump(books,f, indent=4, ensure_ascii=False)