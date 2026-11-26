-- bronze_vendas_crm.sql
-- Camada Bronze: Vendas vindas do Salesforce/CRM
{{ config(materialized='table') }}

select * 
from read_csv_auto('{{ var("data_root") }}bronze/vendas_crm.csv')
