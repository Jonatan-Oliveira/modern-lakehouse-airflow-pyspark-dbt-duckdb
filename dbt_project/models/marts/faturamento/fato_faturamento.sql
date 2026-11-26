-- fato_faturamento.sql
-- Tabela Final de Faturamento (Consolidação de Partes Sequenciais)
-- Camada Gold: Entrega final de Valor para o Negócio - Padrão Moderno Lakehouse

{{ config(materialized='table') }}

with p2_financeiro as (
    select * from {{ ref('fato_faturamento_complementar_parte_2') }}
)

select 
    id_nf,
    nr_serie,
    id_cliente,
    dt_emissao,
    vl_venda_bruta,
    vl_venda_liquida,
    vl_imposto_calculado,
    id_vendedor,
    _generated_at as _processed_at
from p2_financeiro
