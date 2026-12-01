import requests
from bs4 import BeautifulSoup

url = "https://www.ifal.edu.br"
resposta = requests.get(url)
soup = BeautifulSoup(resposta.text, "html.parser")

imagens = soup.find_all("img")

for img in imagens:
    descricao = img.get("alt")
    link_imagem = img.get("src")
    print("Descrição:", descricao)
    print("Link:", link_imagem)
    print("---")