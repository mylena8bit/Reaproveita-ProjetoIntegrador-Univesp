# 🌿 REAPROVEITA

Projeto Integrador sustentável desenvolvido para a Universidade Virtual do Estado de São Paulo (UNIVESP). 🌱

## 1. Visão Geral

O Reaproveita é uma solução acadêmica para combater o desperdício de alimentos, conectar excedentes alimentares a instituições sociais e apoiar a tomada de decisão por meio de indicadores operacionais e analíticos.

A plataforma combina:

- cadastro de doações alimentares;
- gestão de instituições receptoras;
- registro de destinações e acompanhamento de entregas;
- indicadores principais para monitoramento de impacto;
- estrutura analítica pronta para ETL, Data Mart e visualização com Metabase.

O projeto foi pensado como uma solução de apoio à sustentabilidade, economia circular e impacto social, com foco em uso acadêmico, demonstração funcional e apresentação para banca.

## 2. Problema

O desperdício de alimentos é um problema ambiental, econômico e social relevante no Brasil e no mundo. Muitas vezes, alimentos ainda aptos ao consumo são descartados por falta de logística, visibilidade e conexão entre doadores e instituições que atendem pessoas em situação de vulnerabilidade.

Esse cenário gera:

- perda de alimentos nutritivos;
- desperdício de recursos naturais e energia;
- impacto direto em famílias atendidas por instituições sociais;
- baixa visibilidade de dados para planejamento e decisão.

## 3. Solução Proposta

O projeto Reaproveita cria uma ponte entre:

- doadores de alimentos excedentes;
- instituições sociais e de apoio;
- dados operacionais e indicadores de impacto.

A solução permite registrar doações, identificar itens disponíveis, atribuir instituições receptoras e acompanhar a trajetória de cada material até a destinação.

Além disso, o sistema estrutura uma camada de dados analíticos para futuras métricas, relatórios e dashboards.

## 4. Objetivos do Projeto

### Objetivo geral

Combater o desperdício de alimentos conectando doadores a instituições que necessitam de alimentos.

### Objetivos específicos

- facilitar o cadastro de alimentos excedentes;
- organizar a rede de instituições cadastradas;
- registrar a destinação de alimentos entre doação e instituição;
- reduzir a falta de visibilidade do processo logístico;
- gerar indicadores de impacto e operação;
- preparar a arquitetura para evolução para BI e tomada de decisão.

## 5. Arquitetura da Solução

```mermaid
flowchart LR
    U[Usuário] --> F[Frontend React + Vite]
    F --> API[API FastAPI]
    API --> DB[(PostgreSQL)]
    DB --> ETL[ETL Python + Pandas]
    ETL --> DM[(Data Mart)]
    DM --> MB[Metabase]
```

### Camadas principais

- Frontend: interface web para operação e visualização de dados.
- API FastAPI: backend responsável pela lógica, validação e endpoints REST.
- PostgreSQL: banco relacional para persistência operacional.
- ETL: extração, transformação e carregamento dos dados analíticos.
- Data Mart: estrutura analítica para indicadores e consulta.
- Metabase: plataforma de visualização para dashboards e BI.

## 6. Tecnologias Utilizadas

- React + Vite
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pandas
- Metabase
- Docker
- GitHub
- Pytest
- Python 3.12+

## 7. Estrutura do Projeto

```text
Reaproveita-ProjetoIntegrador-Univesp/
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── models/
│   │   ├── routers/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── database.py
│   │   ├── main.py
│   │   └── seed.py
│   ├── tests/
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   ├── Dockerfile
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── etl/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── pipeline.py
│   └── requirements.txt
├── database/
│   ├── init.sql
│   └── data_mart.sql
├── docs/
│   ├── arquitetura.md
│   └── etl.md
├── .env.example
├── .gitignore
├── docker-compose.yml
├── README.md
└── LICENSE
```

## 8. Como Executar Localmente

### Pré-requisitos

- Git
- Docker e Docker Compose
- Python 3.12+
- Node.js 20+

### Clone do repositório

```bash
git clone https://github.com/<usuario>/Reaproveita-ProjetoIntegrador-Univesp.git
cd Reaproveita-ProjetoIntegrador-Univesp
```

### Instalar dependências

#### Backend

```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate  # Windows
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

#### Frontend

```bash
cd ../frontend
npm install
```

### Subir containers

```bash
docker compose up -d
```

Esse comando inicializa os serviços principais:

- PostgreSQL
- Backend FastAPI
- Frontend React
- Metabase

### Acessar a aplicação

- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Metabase: http://localhost:3000

### Iniciar backend manualmente

```bash
cd backend
source .venv/Scripts/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Iniciar frontend manualmente

```bash
cd frontend
npm run dev -- --host 0.0.0.0 --port 5173
```

## 9. Banco de Dados

A solução utiliza PostgreSQL como banco principal para a camada operacional, com estrutura dividida em tabelas centrais para:

- doações;
- instituições;
- destinações;
- indicadores e métricas.

As principais entidades do sistema incluem:

- `donations` / `doacoes`
- `institutions` / `instituicoes`
- `destinations` / `destinacoes`

Além disso, o projeto inclui um schema analítico para suportar o ETL e a criação do Data Mart.

## 10. API REST

A API principal é exposta pelo FastAPI e oferece endpoints para operação e consulta do sistema.

### Doações

- `GET /donations`
- `GET /donations/{id}`
- `POST /donations`
- `PUT /donations/{id}`
- `DELETE /donations/{id}`

Aliases em português:

- `GET /doacoes`
- `GET /doacoes/{id}`
- `POST /doacoes`
- `PUT /doacoes/{id}`
- `DELETE /doacoes/{id}`

### Instituições

- `GET /institutions`
- `GET /institutions/{id}`
- `POST /institutions`
- `PUT /institutions/{id}`
- `DELETE /institutions/{id}`

Aliases em português:

- `GET /instituicoes`
- `GET /instituicoes/{id}`
- `POST /instituicoes`
- `PUT /instituicoes/{id}`
- `DELETE /instituicoes/{id}`

### Destinações

- `GET /destinations`
- `POST /destinations`

### Indicadores

- `GET /dashboard/metrics`
- `GET /dashboard/indicadores`
- `GET /indicadores`

## 11. Engenharia de Dados

O projeto inclui uma camada de engenharia de dados baseada em ETL para transformar dados operacionais em um modelo analítico.

### Fluxo ETL

1. Extração de dados operacionais;
2. Limpeza e padronização de registros;
3. Validação de campos e integridade;
4. Transformação para modelos analíticos;
5. Carga no Data Mart;
6. Disponibilização para dashboards e BI.

### Benefícios da estrutura analítica

- agregação por categoria e período;
- padronização de dados para relatórios;
- preparação para BI e visualização em Metabase;
- suporte a indicadores de impacto social e operacional.

## 12. Dashboard

O sistema disponibiliza indicadores principais tais como:

- total de doações registradas;
- doações disponíveis;
- doações encaminhadas ou concluídas;
- número de instituições cadastradas;
- quantidade total de alimentos relacionados;
- métricas de impacto e sustentabilidade.

Esses indicadores podem ser visualizados no frontend e ampliados em dashboards analíticos via Metabase.

## 13. Integrantes

### Responsáveis pelo projeto

- Mylena Silva

## 14. Universidade

Universidade Virtual do Estado de São Paulo (UNIVESP)

Projeto Integrador

## 15. Licença

Uso acadêmico.

Este projeto foi desenvolvido para fins didáticos, acadêmicos e de apresentação em contexto universitário.

## Checklist Final

✅ Frontend

✅ Backend

✅ Banco de Dados

✅ API

✅ ETL

✅ Data Mart

✅ Dashboard

✅ Docker

✅ Documentação

✅ GitHub

## 🌿 Sustentabilidade e impacto

O Reaproveita foi pensado para reduzir desperdício de alimentos, fortalecer a doação solidária e conectar a tecnologia à ação social e ambiental.