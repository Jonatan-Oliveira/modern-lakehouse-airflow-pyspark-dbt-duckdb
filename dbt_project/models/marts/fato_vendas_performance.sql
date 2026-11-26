-- fato_vendas_performance.sql
-- Camada Gold: Agregações para o negócio (Data Smart) - Padrão Moderno Lakehouse

{{ config(materialized='table') }}

with vendas as (
    select * from {{ ref('silver_vendas') }}
)

select
    produto,
    count(id_venda) as total_vendas,
    sum(quantidade) as total_itens_vendidos,
    sum(valor_total) as receita_total,
    avg(valor_total) as ticket_medio,
    current_timestamp as _processed_at
from vendas
group by 1
order by receita_total desc
