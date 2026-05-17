import requests


def consultaAPI():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro ao acessar a API: {response.status_code}")
        return []

def formataResposta(user):
    return (
        f"\nID: {user['id']}\n"
        f"Nome: {user['name']}\n"
        f"Username: {user['username']}\n"
        f"Email: {user['email']}\n"
        f"Endereço: {user['address']['street']}, {user['address']['suite']}, "
        f"{user['address']['city']} - CEP: {user['address']['zipcode']}\n"
        f"Telefone: {user['phone']}\n"
        f"Website: {user['website']}\n"
        f"Empresa: {user['company']['name']} - \"{user['company']['catchPhrase']}\"\n"
    )

def main():
    users = consultaAPI()
    print("\n===Lista de Usuários da API:===\n")
    for user in users:
        print(formataResposta(user))
        print("-"*40)

if __name__ == "__main__":
    main()