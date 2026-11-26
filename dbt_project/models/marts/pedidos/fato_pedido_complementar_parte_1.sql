-- fato_pedido_complementar_parte_1.sql
-- Parte 1: Base de Pedidios Brutos (Gold Complementar)
-- Camada: Gold (Padrão de organização sequencial)

{{ config(
    materialized='view'
) }}

select 
    id_venda as id_pedido,
    data_venda as dt_pedido,
    produto,
    quantidade,
    valor_total as vl_total_pedido,
    origem
from {{ ref('silver_vendas') }}
