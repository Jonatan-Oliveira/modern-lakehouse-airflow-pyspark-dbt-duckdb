-- fato_pedido_complementar_parte_2.sql
-- Parte 2: Lógica de Classificação de Pedidos (Gold Complementar)
-- Camada: Gold (Padrão de organização sequencial)

{{ config(
    materialized='view'
) }}

with p1_base as (
    select * from {{ ref('fato_pedido_complementar_parte_1') }}
)

select 
    *,
    case 
        when vl_total_pedido > 1000 then 'G' 
        when vl_total_pedido between 500 and 1000 then 'M'
        else 'P'
    end as ds_faixa_pedido,
    current_timestamp as _generated_at
from p1_base
