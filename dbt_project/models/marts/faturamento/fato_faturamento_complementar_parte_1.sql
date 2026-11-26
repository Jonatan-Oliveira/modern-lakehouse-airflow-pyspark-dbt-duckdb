-- fato_faturamento_complementar_parte_1.sql
-- Parte 1: Base de Faturamento Protheus (Gold Complementar)
-- Camada: Gold (Padrão de organização sequencial)

{{ config(
    materialized='view'
) }}

select 
    id_nf,
    nr_serie,
    id_cliente,
    dt_emissao,
    vl_venda_bruta,
    vl_taxa_imposto,
    id_vendedor
from {{ ref('silver_protheus_faturamento') }}
