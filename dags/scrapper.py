# Selenium modules for controlling Chrome browser
from selenium.webdriver import Chrome  # For initializing and controlling the Chrome browser
from selenium import webdriver  # Provides access to the webdriver, allowing interaction with web browsers
from selenium.webdriver.chrome.options import Options  # For configuring Chrome browser options (e.g., headless mode)
from selenium.webdriver.chrome.service import Service  # For managing the ChromeDriver service (e.g., starting, stopping)

# Selenium modules for interacting with web elements
from selenium.webdriver.common.by import By  # For locating elements on a webpage (e.g., By.ID, By.XPATH)
from selenium.webdriver.support.ui import Select  # For interacting with <select> HTML elements (dropdowns)
from selenium.webdriver.support.ui import WebDriverWait  # For implementing explicit waits until a condition is met
from selenium.webdriver.support import expected_conditions as EC  # For defining conditions to wait for (e.g., element visibility)
from selenium.webdriver.chrome.service import Service as ChromeService


# Other useful libraries
from fake_useragent import UserAgent  # For generating random user agents to mimic different browsers
import time  # For adding delays (e.g., time.sleep) during the script execution
from bs4 import BeautifulSoup  # For parsing and extracting data from HTML content
import pandas as pd  # For data manipulation, analysis, and creating DataFrames
    
def scrape_data(output_path: str):
    ua = UserAgent()

    options = Options()
    options.binary_location = "/usr/bin/google-chrome-stable"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--blink-settings=imagesEnabled=false")
    options.add_argument(f"user-agent={ua.random}")

    service = Service("/usr/local/bin/chromedriver")
    url = "https://magnum.kz/catalog?city=almaty"

    driver = webdriver.Chrome(service=service, options=options)
    driver.get(url)

    # ----------------------------
    # Ждём загрузку блока категорий
    # ----------------------------
    category_block = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "page-catalog__filter-categories"))
    )

    # Находим все категории
    categories = category_block.find_elements(By.CLASS_NAME, "page-catalog__filter-item")

    all_products_data = []

    for cat in categories:
        # Получаем название категории
        category_name = cat.find_element(By.TAG_NAME, "h6").text.strip()

        # Прокручиваем к категории и кликаем через JS (надёжно)
        driver.execute_script("arguments[0].scrollIntoView(true);", cat)
        driver.execute_script("arguments[0].click();", cat)

        # Ждём, пока прогрузятся товары
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "product-block"))
        )

        time.sleep(1)  # небольшой буфер на подгрузку

        # Находим все товары на странице
        products = driver.find_elements(By.CLASS_NAME, "product-block")

        # Берём только первые 3 товара
        for product in products:
            # Название (может быть несколько <span>)
            descr_spans = product.find_elements(By.CLASS_NAME, "product-block__descr")
            name = " ".join([span.text for span in descr_spans])

            # Старая цена (если есть)
            old_price_elem = product.find_elements(By.CLASS_NAME, "product-block__old-price")
            old_price = old_price_elem[0].text if old_price_elem else None

            # Текущая цена
            price_elem = product.find_elements(By.CLASS_NAME, "product-block__price")
            price = price_elem[0].text if price_elem else None

            # Сохраняем
            all_products_data.append({
                "category": category_name,
                "name": name,
                "old_price": old_price,
                "price": price
            })

    # Закрываем браузер
    driver.quit()


    # Сохраняем в DataFrame
    df = pd.DataFrame(all_products_data)
    df.to_csv(output_path, index=False, encoding="utf-8")


if __name__ == "__main__":
    scrape_data('../data/raw.csv')
    print("Scraping done!")