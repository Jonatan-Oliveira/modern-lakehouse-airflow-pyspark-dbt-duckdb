-- bronze_metas_igi.sql
-- Camada Bronze: Metas de IGI vindas do SharePoint/Excel CSV
{{ config(materialized='table') }}

select * 
from read_csv_auto('{{ var("data_root") }}bronze/sharepoint/metas/braveo_metas_igi.csv')
