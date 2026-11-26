-- bronze_faturamento_protheus.sql
-- Camada Bronze: Faturamento mestre vindo do Totvs Protheus (Padrão)
{{ config(materialized='table') }}

select * 
from read_csv_auto('{{ var("data_root") }}bronze/protheus/faturamento_protheus.csv')
