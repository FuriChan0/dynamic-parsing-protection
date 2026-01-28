from selenium import webdriver
from selenium.webdriver.common.by import By

url = "http://127.0.0.1:8000/v4"

driver = webdriver.Chrome()
driver.get(url)

products = driver.find_elements(By.CLASS_NAME, "product")

for product in products:
    classes = product.get_attribute("class")
    if "fake" in classes:
        continue
    name = product.find_element(By.TAG_NAME, "h2").text
    price = product.find_element(By.CLASS_NAME, "price").text
    stock = product.find_element(By.CLASS_NAME, "stock").text
    print(f"Наименование: {name}, Цена: {price}, В наличии: {stock}")

driver.quit()