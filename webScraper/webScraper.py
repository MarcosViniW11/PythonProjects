import requests
from bs4 import BeautifulSoup

# 1. Definir a URL
url = "http://books.toscrape.com/"

# 2. Fazer a requisição HTTP
response = requests.get(url)

# Verificar se a conexão deu certo (status 200)
if response.status_code == 200:
    # 3. Criar o objeto BeautifulSoup para parsear o HTML
    soup = BeautifulSoup(response.content, 'html.parser')

    # 4. Encontrar os dados (ex: todos os títulos de livros em tags <h3>)
    livros = soup.find_all('h3')

    print(f"Encontrei {len(livros)} livros na página:\n")

    for livro in livros:
        # Extrair o texto dentro da tag <a> que está dentro do <h3>
        titulo = livro.find('a')['title']
        print(f"- {titulo}")
else:
    print(f"Erro ao acessar o site: {response.status_code}")