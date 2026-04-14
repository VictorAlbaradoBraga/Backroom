import requests

def testar_api():
    url = "http://179.191.232.154:11434/api/chat"  # coloque a URL da sua API
    headers = {"Content-Type": "application/json"}
    payload = {
        "messages": [
            {"role": "system", "content": "Você é um assistente útil."},
            {"role": "user", "content": "Olá, IA!"}
        ]
    }

    try:
        print(f"Enviando requisição para: {url}")
        response = requests.post(url, headers=headers, json=payload, timeout=10)

        print("Status Code:", response.status_code)
        print("Resposta:", response.text)

    except requests.exceptions.RequestException as e:
        print("Erro de conexão:", e)

if __name__ == "__main__":
    testar_api()
