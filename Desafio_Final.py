from openai import OpenAI
import json
import pandas as pd
import time

client_openai = OpenAI(
    base_url = "http://127.0.0.1:1234/v1",
    api_key = "lm-studio",
)

lista_de_resenhas = []
lista_de_dicionarios = []

with open('Resenhas_App_ChatGPT.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        lista_de_resenhas.append(linha.strip())

print(f"Foi possível carregar {len(lista_de_resenhas)} resenhas.")
print("Aqui está a primeira resenha como exemplo:")
print(lista_de_resenhas[0])

for linha in lista_de_resenhas:
    resposta = client_openai.chat.completions.create(
        model = "google/gemma-3n-e4b",
        messages = [
            {
                "role": "system",
                "content": "Vocé uma assistente de IA que analisa e classifica resenhas de apps"
            },
            {
                "role": "user",
                "content": f"Analise essa resenha, traduza para ptBR e classifique como positiva, negativa ou neutra: {linha}"
            }
        ],
        response_format = {
            "type": "json_schema",
            "json_schema": {
                "usuario": "nome do usuário",
                "resenha": "resenha do usuário",
                "resenha_traduzida": "traducao da resenha para ptBR",
                "avaliacao": "avaliacao da resenha como positiva, negativa ou neutra",
                "schema": {
                    "type": "object",
                    "properties": {
                        "usuario": {"type": "string"},
                        "resenha": {"type": "string"},
                        "resenha_traduzida": {"type": "string"},
                        "avaliacao": {"type": "string"}
                    }
                }
            }
        },
        temperature = 1.0,
    )
    dicionario_resenhas = json.loads(resposta.choices[0].message.content)
    print(dicionario_resenhas)
    lista_de_dicionarios.append(dicionario_resenhas)
    time.sleep(1)


def analisar_dados(lista_de_dicionarios):
    df = pd.DataFrame(lista_de_dicionarios)
    contagem_avaliacoes = df['avaliacao'].value_counts()
    contagem_avaliacoes.index.name = "Total de Avalições: "
    resenhas_traduzidas_unidas = '#'.join(df['resenha_traduzida'].astype(str))
    return contagem_avaliacoes,resenhas_traduzidas_unidas

print(analisar_dados(lista_de_dicionarios))





