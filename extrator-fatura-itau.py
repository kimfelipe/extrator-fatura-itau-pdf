import pdfplumber
import pandas as pd
import re
import os

# pasta "faturas" na mesma raiz do script
pasta = os.path.join(os.path.dirname(__file__), "faturas")

if not os.path.exists(pasta):
    print("Pasta 'faturas' não encontrada.")
    exit()

pdf_files = [
    os.path.join(pasta, f)
    for f in os.listdir(pasta)
    if f.lower().endswith(".pdf")
]

transacoes = []

padrao = re.compile(r"(\d{2}/\d{2})\s+(.*?)\s+(-?\d+,\d{2})")

for pdf_path in pdf_files:

    nome_arquivo = os.path.basename(pdf_path)

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            texto = page.extract_text()

            if texto:
                linhas = texto.split("\n")

                for linha in linhas:
                    m = padrao.search(linha)

                    if m:
                        data = m.group(1)
                        descricao = m.group(2)
                        valor = float(m.group(3).replace(",", "."))

                        transacoes.append([
                            nome_arquivo,
                            data,
                            descricao,
                            valor
                        ])

df = pd.DataFrame(
    transacoes,
    columns=["arquivo", "data", "descricao", "valor"]
)
#arquivo será separado por ";" e o decimal será "," para não confundir o text-to-columns no excel
df.to_csv("faturas.csv", index=False, sep=";", decimal=",")

print("Arquivo gerado: faturas.csv")