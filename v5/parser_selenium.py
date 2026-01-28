from selenium import webdriver
from selenium.webdriver.common.by import By
import time

url = "http://127.0.0.1:8000/v5"

driver = webdriver.Chrome()
driver.get(url)

time.sleep(5)

products = driver.find_elements(By.CLASS_NAME, "product")

for product in products:
    name = product.find_element(By.TAG_NAME, "h2").text
    price = product.find_element(By.CLASS_NAME, "price").text
    stock = product.find_element(By.CLASS_NAME, "stock").text
    print(f"Наименование: {name}, Цена: {price}, В наличии: {stock}")

driver.quit()