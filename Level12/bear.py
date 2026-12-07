import requests
import pandas
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from book import Book

#requests the site and error out if not available
url = "https://books.toscrape.com/index.html"
response = requests.get(url, timeout=10)
response.raise_for_status()

#convert the html into a searchable beautiful soup
soup = BeautifulSoup(response.text, "html.parser")

#empty list to en=ventually store books in
books = []


while
    #find all the books on the current page
    book_cards = soup.select("article.product_pod")

    #go through each card in the list
    for card in book_cards:

        #find the title
        title_link = card.select_one("h3 a")
        title = title_link["title"]

        print(title)

        price_text = card.select_one("p.price_color").get_text(strip=True)
        price = round(float(price_text.replace("Â£", "")), 2)
        print(price)

        #rating_text = card.select_one("p.star_rating")

        #rating_word = next(class_name,)

        availability_text = card.select_one("p.instock.availability").get_text(" ", strip=True)
        availability = availability_text

        print(availability)

        url_link = urljoin(url, title_link["href"])
        url = url_link

        print(url)

book = Book(
    title,
    price,
    availability,
    url
)

books.append(book)










#response = requests.get(url, timeout=10)
#response.raise_for_status()

#soup = bs4.BeautifulSoup(response.text, "html.parser")

#category_links = soup.select("ul.nav-list ul li a")

#category_names = []

#for link in category_links:
#    category_name = link.get_text(strip=True)
#    category_names.append(category_name)

#categories = pandas.DataFrame({"Category": category_names})

#categories.to_csv("Level12/book_categories.csv", index=False)
