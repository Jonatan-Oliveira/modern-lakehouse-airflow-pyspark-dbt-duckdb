-- Padrão Moderno Lakehouse: Camada Silver
{{ config(materialized='table') }}

with source_data as (
    select * from read_parquet('{{ var("data_root") }}silver/vendas_silver/*.parquet')
)

select
    id_venda,
    data_venda,
    cliente,
    produto,
    vendedor,
    quantidade,
    valor_total,
    origem,
    _processed_at
from source_data
