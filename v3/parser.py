import requests
from bs4 import BeautifulSoup

url = "http://127.0.0.1:8000/v3"

response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
#name = soup.find('h2').text
#price = soup.find('span', class_='price').text

print(soup)