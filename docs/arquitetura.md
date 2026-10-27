# Arquitetura do sistema Reaproveita

## Visão geral

O projeto segue uma arquitetura em camadas com separação entre dados operacionais e dados analíticos.

```mermaid
flowchart LR
    U[Usuário] --> F[Frontend React + Vite]
    F --> API[API FastAPI]
    API --> DB[(PostgreSQL)]
    DB --> ETL[ETL Python + Pandas]
    ETL --> DM[(Analytics / Data Mart)]
    DM --> METABASE[Metabase]
```

## Camadas

### 1. Frontend
- React + Vite
- Navegação por rotas
- Operações de cadastro, listagem e dashboard

### 2. Backend
- FastAPI
- Endpoints REST
- SQLAlchemy + Pydantic
- Validações, regras de negócio e persistência

### 3. Banco operacional
- PostgreSQL
- Tabelas de doações, instituições e destinações
- Índices e constraints básicas

### 4. ETL
- Extração das tabelas operacionais
- Transformação e limpeza com Pandas
- Padronização de categorias, unidades e datas
- Carga para o schema analytics

### 5. Data Mart
- Dimensões: tempo, alimento, instituição
- Fato: doações
- Preparado para relatórios analíticos e dashboard

### 6. BI / Dashboard
- Metabase conectado ao PostgreSQL
- KPIs e indicadores operacionais/analíticos

## Regras de negócio principais
- Quantidade deve ser maior que zero
- Data de validade deve ser válida e não vencida
- Doações só podem ser destinadas se houver quantidade restante
- Status da doação é atualizado conforme destino

## Observações
- O data mart é construído em schema separado para preservar a camada OLTP
- O ETL é executado por script Python de forma reproduzível
