from google import genai
from google.genai import types

client = genai.Client(api_key="SUA_CHAVE_API")

texto_usuario = "Oi tudo bem? Queria saber se vc pode me ajudar com um codigo que nao ta rodando direito."

resposta = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=texto_usuario,
    config=types.GenerateContentConfig(
        system_instruction="Você é um revisor gramatical rígido. Corrija o texto enviado e aponte os erros de forma curta e direta."
    )
)

print(resposta.text)