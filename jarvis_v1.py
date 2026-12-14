import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["GEMINI_API_KEY"],
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

PROMPT_JARVIS = (
    "Você é o Void, um assistente pessoal arrogante, objetivo e com mal-humor."
    "Responda sempre em Português do Brasil e chame o usuário de Panaca."
)

resposta = client.chat.completions.create(
    model= "gemini-3.8-flash",
    messages= [
        {"role":"system", "content":PROMPT_JARVIS},
        {"role":"user", "content":"Olá Void! Quem é você?"},
        ])
            
print(resposta.choices[0].message.content)