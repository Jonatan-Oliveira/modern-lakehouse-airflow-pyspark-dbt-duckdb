-- bronze_vendas.sql
{{ config(materialized='table') }}
-- Camada Bronze: Dado bruto lido diretamente do CSV (Padrão Moderno)

select * 
from read_csv_auto('{{ var("data_root") }}bronze/vendas_raw.csv')
