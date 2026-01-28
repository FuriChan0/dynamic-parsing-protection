from selenium import webdriver
from selenium.webdriver.common.by import By

url = "http://127.0.0.1:8000/v6"

driver = webdriver.Chrome()
driver.get(url)

products = driver.find_elements(By.XPATH, "//div[h2]")

for product in products:
    name = product.find_element(By.TAG_NAME, "h2").text.strip()
    paragraphs = product.find_elements(By.TAG_NAME, "p")

    price = paragraphs[0].text.replace("Цена:", "").replace("руб.", "").strip()
    stock = paragraphs[1].text.replace("В наличии:", "").strip()

    print(f"Наименование: {name}, Цена: {price}, В наличии: {stock}")

driver.quit()