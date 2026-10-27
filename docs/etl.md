# ETL do Reaproveita

O pipeline foi pensado para ser simples e demonstrável no MVP.

## Fluxo

1. `extract.py` lê as tabelas operacionais do PostgreSQL.
2. `transform.py` padroniza textos, normaliza datas e monta dimensões simples.
3. `load.py` grava as tabelas analíticas no schema `analytics`.
4. `pipeline.py` orquestra o processo completo.

## Camada analítica

O primeiro carregamento cria:

- `analytics.dim_food`
- `analytics.dim_institution`
- `analytics.dim_time`
- `analytics.fact_donations`

## Execução

Configure `DATABASE_URL` no `.env` e rode:

```bash
cd etl
python pipeline.py
```

O pipeline recria as tabelas analíticas a cada execução, o que é suficiente para a primeira versão do projeto.