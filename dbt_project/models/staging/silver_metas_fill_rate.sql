-- silver_metas_fill_rate.sql
-- Camada Silver: Metas de Fill Rate (Padrão)
{{ config(materialized='table') }}

select 
    substring(cast(ano_mes as varchar), 1, 7) as competencia,
    cliente as investida,
    " denominador_igi " as meta_faturamento,
    'FILL_RATE' as tipo_meta,
    _processed_at
from read_parquet('{{ var("data_root") }}silver/metas_silver/*.parquet')
