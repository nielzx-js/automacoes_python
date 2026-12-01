import requests
from bs4 import BeautifulSoup

url = "https://www.ifal.edu.br"
resposta = requests.get(url)
soup = BeautifulSoup(resposta.text, "html.parser")

links_menu = soup.select("nav a")

for item in links_menu:
    texto = item.get_text(strip=True)
    link = item.get("href")
    print(texto, "->", link)