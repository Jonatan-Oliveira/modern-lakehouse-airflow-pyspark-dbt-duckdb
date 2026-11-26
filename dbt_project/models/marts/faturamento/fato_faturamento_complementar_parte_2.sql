-- fato_faturamento_complementar_parte_2.sql
-- Parte 2: Cálculo Financeiro de Impostos (Gold Complementar)
-- Camada: Gold (Padrão de organização sequencial)

{{ config(
    materialized='view'
) }}

with p1_base as (
    select * from {{ ref('fato_faturamento_complementar_parte_1') }}
)

select 
    *,
    round(vl_venda_bruta * vl_taxa_imposto, 2) as vl_imposto_calculado,
    round(vl_venda_bruta * (1 - vl_taxa_imposto), 2) as vl_venda_liquida,
    current_timestamp as _generated_at
from p1_base
