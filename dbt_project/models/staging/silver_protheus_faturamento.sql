-- silver_protheus_faturamento.sql
-- Camada: Silver (Engenharia de Dados Protheus)
{{ config(materialized='table') }}

with source_data as (
    select * from read_parquet('{{ var("data_root") }}silver/protheus_faturamento/*.parquet')
)

select 
    cast(id_nota as string) as id_nf,
    cast(serie as string) as nr_serie,
    cast(cod_cliente as string) as id_cliente,
    cast(data_emissao as date) as dt_emissao,
    cast(valor_bruto as double) as vl_venda_bruta,
    cast(imposto_aliquota as double) as vl_taxa_imposto,
    cast(vendedor as string) as id_vendedor,
    _processed_at
from source_data
