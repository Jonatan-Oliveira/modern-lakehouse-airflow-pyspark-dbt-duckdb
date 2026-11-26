-- fato_atingimento_metas.sql
{{ config(materialized='table') }}

with vendas_mensais as (
    -- Agrega as vendas do Salesforce/CSV por Mês e Origem
    select 
        strftime(data_venda, '%Y-%m') as competencia,
        origem,
        sum(valor_total) as faturamento_realizado,
        count(distinct id_venda) as qtd_pedidos
    from {{ ref('silver_vendas') }}
    group by 1, 2
),

metas_mensais as (
    -- Busca as metas vindas do SharePoint
    select 
        competencia,
        investida,
        sum(meta_faturamento) as faturamento_planejado
    from {{ ref('silver_metas_fill_rate') }}
    group by 1, 2
)

select 
    v.competencia,
    v.origem,
    v.faturamento_realizado,
    m.faturamento_planejado,
    round((v.faturamento_realizado / nullif(m.faturamento_planejado, 0)) * 100, 2) as pct_atingimento,
    current_timestamp as _generated_at
from vendas_mensais v
left join metas_mensais m on cast(v.competencia as varchar) = cast(m.competencia as varchar)
                          and v.origem = m.investida
order by v.competencia desc, v.origem
