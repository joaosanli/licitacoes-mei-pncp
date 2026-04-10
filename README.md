# ETL PNCP para oportunidades de contratação
LINK PARA A APRESENTAÇÃO: https://docs.google.com/presentation/d/1pc9PgvLycYPp47XXDM8YJLvaFk_K_Y2AVabVygwRkI4/edit?usp=sharing

## Grupo
João Lucas Santos Lira

Priscila Maciel de Lima

## Descrição
Este projeto implementa um pipeline ETL em Python para consumir dados da API do Portal Nacional de Contratações Públicas (PNCP), transformar os registros e persisti-los no MongoDB Atlas.

A proposta foi estruturada de acordo com os padrões discutidos na disciplina de Engenharia de Dados: separação por responsabilidade, orientação a objetos, docstrings e documentação da arquitetura e da execução do fluxo.

## Objetivo
Construir um ETL que:
- extraia dados da API do PNCP;
- trate e padronize os registros retornados;
- persista os dados em uma coleção do MongoDB Atlas;
- permita reprocessamento sem duplicação, via `upsert`.

## Arquitetura da solução
O projeto foi dividido em camadas:

- `extract.py`: responsável por acessar a API do PNCP;
- `transform.py`: responsável pela limpeza e padronização dos dados;
- `load.py`: responsável por carregar os documentos no MongoDB Atlas;
- `pipeline.py`: responsável por orquestrar as etapas do ETL;
- `main.py`: ponto de entrada da aplicação.

## Estrutura do projeto

```bash
pncp-etl/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── main.py
├── config/
│   └── settings.py
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
└── tests/
    └── test_transform.py
```

## Fluxo de dados
1. O usuário informa os parâmetros da consulta.
2. A aplicação consome a rota de contratações/propostas da API do PNCP.
3. Os dados retornados são transformados para um formato padronizado.
4. Cada documento recebe um identificador único e metadados de ingestão.
5. Os registros são persistidos no MongoDB Atlas.
6. Caso o documento já exista, ele é atualizado em vez de duplicado.

## Tecnologias utilizadas
- Python
- Requests
- PyMongo
- MongoDB Atlas
- Python Dotenv

## Como executar

### 1. Criar e ativar o ambiente virtual
No Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

No Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 3. Configurar as variáveis de ambiente
Crie um arquivo `.env` na raiz do projeto com base no arquivo `.env.example`.

Exemplo:

```env
MONGO_URI=mongodb+srv://<usuario>:<senha>@<cluster>/<db>?retryWrites=true&w=majority
MONGO_DB=pncp
MONGO_COLLECTION=propostas
```

### 4. Executar o projeto

```bash
python main.py
```

## Exemplo de consulta
No arquivo `main.py`, há um exemplo de execução com os seguintes parâmetros:
- `data_final="20260430"`
- `codigo_modalidade_contratacao=8`
- `uf="PE"`
- `pagina=1`
- `tamanho_pagina=50`

Esses valores podem ser alterados conforme a necessidade do grupo.

## Decisões de modelagem
- O MongoDB Atlas foi escolhido por lidar bem com documentos JSON e estruturas semiestruturadas.
- Os dados originais retornados pela API são preservados no campo `raw` para rastreabilidade.
- Foi adotado `upsert` para evitar duplicações durante novas execuções.
- Uma classificação simples de aderência a MEI foi incluída como exemplo de regra de negócio adicional.

## Melhorias futuras
- Paginação automática de múltiplas páginas da API.
- Criação de dashboard com métricas por UF e modalidade.
- Persistência adicional em SQLite ou PostgreSQL.
- Criação de filtros avançados para classificação de oportunidades aderentes a MEI.
- Testes unitários mais abrangentes.

