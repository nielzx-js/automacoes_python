from google import genai
from google.genai import types

client = genai.Client(api_key="SUA_CHAVE_API")

prompt = "Crie um slogan curto para uma cafeteria voltada para programadores."
resp_baixa = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(temperature=0.0)
)
resp_alta = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
    config=types.GenerateContentConfig(temperature=1.0)
)

print("Temperatura 0.0:", resp_baixa.text)
print("---")
print("Temperatura 1.0:", resp_alta.text)