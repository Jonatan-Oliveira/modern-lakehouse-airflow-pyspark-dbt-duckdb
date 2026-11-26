-- bronze_metas_fill_rate.sql
-- Camada Bronze: Metas de Fill Rate vindas do SharePoint/Excel CSV
{{ config(materialized='table') }}

select * 
from read_csv_auto('{{ var("data_root") }}bronze/sharepoint/metas/braveo_fill_rate_metas.csv')
