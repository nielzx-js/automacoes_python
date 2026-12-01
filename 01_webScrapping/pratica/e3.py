import requests
from bs4 import BeautifulSoup

url = "https://g1.globo.com/"
resposta = requests.get(url)
soup = BeautifulSoup(resposta.text, "html.parser")

noticias = soup.find_all("a", class_="feed-post-link")
palavra = "tecnologia"

for noticia in noticias:
    titulo = noticia.get_text(strip=True)
    link = noticia.get("href")
    if palavra.lower() in titulo.lower():
        print(titulo)
        print(link)
        print("---")