-- bronze_clientes_crm.sql
-- Camada Bronze: Clientes vindos do Salesforce/CRM
{{ config(materialized='table') }}

select * 
from read_csv_auto('{{ var("data_root") }}bronze/clientes_crm.csv')
