from google import genai
from google.genai import types
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    categoria: str
    palavras_chave: list[str]

client = genai.Client(api_key="SUA_CHAVE_API")

descricao = "Mouse sem fio ergonômico recarregável com sensor óptico de alta precisão para trabalho e jogos."

resposta = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"Extraia os dados deste texto: {descricao}",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Produto,
    )
)

print(resposta.text)