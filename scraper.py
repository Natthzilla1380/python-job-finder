import requests
from bs4 import BeautifulSoup
import csv

print("=" * 50)
print("🔎 SCRAPER DE VAGAS DE EMPREGO 🔎")
print("=" * 50)

palavra_chave = input("Digite a tecnologia/cargo: ")

url = f"https://www.python.org/jobs/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("Erro ao acessar o site.")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

vagas = soup.find_all("li", class_="listing-item")

resultados = []

for vaga in vagas:
    titulo = vaga.find("h2").text.strip()
    
    empresa = vaga.find("span", class_="listing-company-name")
    empresa = empresa.text.strip() if empresa else "Não informado"

    local = vaga.find("span", class_="listing-location")
    local = local.text.strip() if local else "Não informado"

    link = vaga.find("a")["href"]
    link_completo = f"https://www.python.org{link}"

    if palavra_chave.lower() in titulo.lower():
        resultados.append([titulo, empresa, local, link_completo])

print(f"\n✅ {len(resultados)} vagas encontradas!\n")

for vaga in resultados:
    print(f"📌 {vaga[0]}")
    print(f"🏢 {vaga[1]}")
    print(f"📍 {vaga[2]}")
    print(f"🔗 {vaga[3]}")
    print("-" * 50)

with open("vagas.csv", "w", newline="", encoding="utf-8") as arquivo:
    writer = csv.writer(arquivo)

    writer.writerow(["Título", "Empresa", "Local", "Link"])

    writer.writerows(resultados)

print("\n📁 Dados salvos em vagas.csv")