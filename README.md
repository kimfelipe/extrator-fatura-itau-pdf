# Extrator de Fatura Itaú (PDF → CSV)

Parser em Python para extrair transações de faturas do cartão Itaú em PDF e estruturá-las em CSV.

O objetivo é transformar dados pouco estruturados de PDFs em um formato tabular que pode ser facilmente analisado
em ferramentas como Excel, Google Sheets, Power BI ou scripts de análise de dados.

--------------------------------------------------
## COMO FUNCIONA

O script percorre todos os arquivos PDF dentro da pasta "faturas/", extrai as transações encontradas nas faturas e gera um único arquivo chamado "faturas.csv" contendo todas as transações de todas as faturas processadas.

Cada linha do CSV contém:
- nome do arquivo da fatura
- data da transação
- descrição
- valor

Exemplo de saída:
```
arquivo;data;descricao;valor
jan.pdf;12/01;Amazon;34,90
jan.pdf;13/01;Uber;12,50
fev.pdf;02/02;Netflix;-39,90
```
--------------------------------------------------
## INSTALAÇÃO

Clone o repositório ou baixe os arquivos.

Instale as dependências: 
```
pip install -r requirements.txt
```
--------------------------------------------------
## ESTRUTURA DO PROJETO
```
extrator-fatura-itau-pdf
│
├── extrator.py
├── requirements.txt
├── README.md
├── .gitignore
└── faturas
    ├── exemplo1.pdf
    └── exemplo2.pdf
```
A pasta "faturas/" é onde você deve colocar os PDFs das faturas.
O arquivo "faturas.csv" será gerado na raiz do projeto após a execução do script.

--------------------------------------------------
## COMO USAR

### 1. Instalar as dependências:
```
pip install -r requirements.txt
```
### 2. Coloque suas faturas PDF dentro da pasta "faturas/".

Exemplo:
```
faturas/
├── jan.pdf
├── fev.pdf
└── mar.pdf
```
### 3. Execute o script:
```
python extrator.py
```
### 3. O script irá gerar automaticamente o arquivo:
```
faturas.csv
```
Todas as transações extraídas estarão contidas neste arquivo.

--------------------------------------------------
## REQUISITOS

- Python 3.10 ou superior
- Bibliotecas Python:
```
  pdfplumber
  pandas
```
--------------------------------------------------
## LIMITAÇÕES

Este script depende do layout atual das faturas do Itaú.
Caso o banco altere o formato do PDF, pode ser necessário ajustar o padrão de extração no código.

> [!IMPORTANT]
> > PDFs escaneados como imagem não são suportados.

--------------------------------------------------

## LICENÇA

MIT License.