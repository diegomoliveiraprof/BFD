import requests
import json

def consultaAPI():
    url = "http://127.0.0.1:8000/"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro ao acessar a API: {response.status_code}")
        return []

def formataResposta(user):
    return (
        f"\nID: {user['id']}\n"
        f"Nome: {user['nome']}\n"
        f"Email: {user['email']}\n"
        f"Telefone: {user['telefone']}\n"
        f"Cidade: {user['cidade']}\n"
    )

def main():
    pessoas = consultaAPI()
    print("\n===Lista de pessoas:===\n")
    for pessoa in pessoas:
        print(formataResposta(pessoa))
        print("-"*40)

if __name__ == "__main__":
    main()