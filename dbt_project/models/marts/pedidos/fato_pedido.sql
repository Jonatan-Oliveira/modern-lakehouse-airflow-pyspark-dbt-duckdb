-- fato_pedido.sql
-- Tabela Final de Pedidos (Consolidação de Partes Sequenciais)
-- Camada Gold: Granularidade de Item de Pedido - Padrão Moderno Lakehouse

{{ config(materialized='table') }}

with p2_analitico as (
    select * from {{ ref('fato_pedido_complementar_parte_2') }}
)

select 
    id_pedido,
    dt_pedido,
    produto,
    quantidade,
    vl_total_pedido,
    ds_faixa_pedido,
    origem,
    _generated_at as _processed_at
from p2_analitico
