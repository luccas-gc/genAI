import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)
modelo = genai.GenerativeModel("gemini-2.5-flash")

def chat():
    pergunta = input("\nFaça sua pergunta: ")
    resposta = modelo.generate_content(pergunta)
    print("\nResposta:\n")
    print(resposta.text)

def resumir():
    texto = input("\nCole o texto a ser resumido:\n")
    prompt = f"Resuma o texto a seguir em poucas linhas e em português claro, me entregue apenas o resumo:\n\n{texto}"
    resposta = modelo.generate_content(prompt)
    print("\nResumo:\n")
    print(resposta.text)

def traduzir():
    texto = input("\nTexto para traduzir: ")
    idioma = input("\nPara qual idioma deseja traduzir: ")

    prompt = f"Traduza o texto abaixo para o idioma {idioma}. Me de apenas o texto traduzido e nada mais:\n\n{texto}\n\n"

    resposta = modelo.generate_content(prompt)

    print("\nTradução:\n")
    print(resposta.text)

while True:
    print("\n=== Assistente IA ===")
    print("1 - Chat")
    print("2 - Resumir texto")
    print("3 - Traduzir Texto")
    print("0 - Sair")
    opc = input("Selecione uma opção: ")

    if opc == "1":
        chat()
    elif opc == "2":
        resumir()
    elif opc == "3":
        traduzir()
    elif opc == "0":
        print("Saindo..")
        break
    else:
        print("Opção inválida.")
