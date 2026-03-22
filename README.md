#  Парсер книг (Books Scraper)

Скрипт на Python, который собирает данные о книгах с сайта [books.toscrape.com](https://books.toscrape.com/). Сайт специально создан для обучения веб-скрапингу.

## Установка и запуск

###  Установи библиотеки

```bash
pip install requests beautifulsoup4
```

### Запусти скрипт
```
python bookparsing.py
```
### Результат 
```
countries.csv — для Excel
countries.json — для API
```
### 📊 Что собирает 
- Парсит все 50 страниц (1000 книг)
- Собирает:
  - Название книги
  - Рейтинг (1-5 звёзд)
  - Цену (в фунтах)
  - Наличие
- Сохраняет данные в:
  - `books.csv` — для Excel / Google Sheets
  - `books.json` — для API / веб-проектов
- Автоматические повторные попытки при ошибках сети

### Пример данных JSON
```json
{
    "name": "Soumission",
    "rating_class": 1,
    "price": "£50.10",
    "availability": "In stock"
}
```

### Пример вывода CSV
Файл `books.csv` выглядит так
![Результат парсинга](screenshot.png)

```
Название;Рейтинг;Цена;Наличие
A Light in the Attic;3;£51.77;In stock
Tipping the Velvet;1;£53.74;In stock
Soumission;1;£50.10;In stock
Sharp Objects;4;£47.82;In stock
Sapiens: A Brief History of Humankind;5;£54.23;In stock
The Requiem Red;1;£22.65;In stock
The Dirty Little Secrets of Getting Your Dream Job;4;£33.34;In stock
```

## Используемые технологии

- `requests` — загрузка HTML страницы
- `BeautifulSoup` — парсинг HTML
- `csv` — сохранение данных в CSV
- `json` — сохранение данных в JSON
- `time` — паузы между запросами
