import requests
from bs4 import BeautifulSoup
import csv 
import json
import time

url = "https://books.toscrape.com/catalogue/page-1.html"
data = []
with open("books.csv", "w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["Название", "Рейтинг", "Цена", "Наличие"])

    while True:
        for attempt in range(3):
            try:
                response = requests.get(url, timeout=10)
                break
            except:
                time.sleep(3)
        else:
            print("Не удалось загрузить страницу. Завершаю.")
            break  


        soup = BeautifulSoup(response.text, "lxml")
        books = soup.find_all("article", class_="product_pod")

        for book in books: 
        #Названиие
            name = book.find("h3").find("a")["title"]
        #Рейтинг
            rating_tag = book.find("p", class_="star-rating")
            classes = rating_tag.get("class")  
            rating_class = classes[1]   
            match rating_class:
                case "One":
                    rating_class = 1
                case "Two":
                    rating_class = 2
                case "Three":
                    rating_class = 3
                case "Four":
                    rating_class = 4
                case "Five":
                    rating_class = 5        
        #Цена
            price = book.find("p", class_="price_color").text.strip()
            price = price.replace("Â", "")
        #Наличие
            availability = book.find("p", class_="instock availability").text.strip()

        #Список для записи в JSON
            data_dictionary = {
                "name": name,
                "rating_class": rating_class,
                "price": price,
                "availability": availability
            }
            data.append(data_dictionary)
        
            writer.writerow([name, rating_class, price, availability])
        
        
        next_button = soup.find("li", class_="next")
        if next_button:
            next_link = next_button.find("a")["href"]
            url = "https://books.toscrape.com/catalogue/" + next_link
            time.sleep(2)
        else:
            print("Кнопка не найдена")
            with open ("books.json", "w", encoding="utf-8") as file:
                #Запись в JSON
                json.dump(data, file, indent=4,ensure_ascii=False)
                break