-- fato_glossario_dados.sql
-- Camada Gold: Tabela de Metadados e Catálogo de Dados (Padrão)
-- Esta tabela exige que as outras tabelas Gold existam para documentá-las.
-- dbt_dependencies: {{ ref('fato_faturamento') }}, {{ ref('fato_pedido') }}, {{ ref('fato_atingimento_metas') }}, {{ ref('fato_vendas_performance') }}

{{ config(materialized='table') }}

with schema_info as (
    -- No DuckDB, consultamos a information_schema para obter as informações de colunas
    select 
        table_schema as camada,
        table_name as nome_tabela,
        column_name as nome_coluna,
        data_type as tipo_dado,
        -- Aqui buscamos a posição para facilitar a leitura no glossário
        column_default as valor_padrao
    from information_schema.columns
    where table_schema IN ('gold')
    -- Filtro de Governança: Remove a "cozinha" (partes técnicas) do glossário de negócio
    and table_name not like '%_complementar_%'
    and table_name not like '%_parte_%'
    and table_name not like 'fato_glossario%'
)

select 
    camada,
    nome_tabela,
    nome_coluna,
    tipo_dado,
    case 
        when nome_coluna in ('id_venda', 'id_pedido', 'id_nf') then 'ID transacional único originário da fonte de dados.'
        when nome_coluna = 'id_vendedor' then 'Código único de identificação do vendedor/representante.'
        when nome_coluna = 'id_cliente' then 'Código único de identificação comercial do cliente.'
        when nome_coluna = 'data_venda' then 'Data cronológica em que a venda foi efetivada.'
        when nome_coluna = 'cliente' then 'Nome ou razão social do cliente comprador.'
        when nome_coluna = 'produto' then 'Nome comercial do item/SKU vendido.'
        when nome_coluna = 'vendedor' then 'Nome completo do consultor de negócios responsável.'
        when nome_coluna = 'quantidade' then 'Volume quantitativo de itens comercializados na linha.'
        when nome_coluna = 'valor_total' then 'Valor bruto total da transação na origem.'
        when nome_coluna = 'origem' then 'Sistema de origem do dado (CRM, PROTHEUS ou SHAREPOINT).'
        when nome_coluna = 'competencia' then 'Mês e ano de referência para análise de performance (AAAA-MM).'
        when nome_coluna = 'faturamento_planejado' then 'Valor da meta de faturamento estabelecida para o período.'
        when nome_coluna = 'faturamento_realizado' then 'Total de faturamento efetivamente faturado no ERP.'
        when nome_coluna = 'pct_atingimento' then 'Indicador de performance: Realizado vs Planejado (%).'
        when nome_coluna in ('vl_venda_bruta', 'vl_total_pedido') then 'Montante total bruto sem deduções ou impostos.'
        when nome_coluna = 'vl_venda_liquida' then 'Faturamento líquido disponível após deduções e impostos.'
        when nome_coluna = 'vl_imposto_calculado' then 'Total de impostos incidentes sobre a operação fiscal.'
        when nome_coluna in ('dt_emissao', 'dt_pedido') then 'Data oficial do registro da operação no sistema.'
        when nome_coluna = 'nr_serie' then 'Número de série da nota fiscal de faturamento.'
        when nome_coluna = 'ds_faixa_pedido' then 'Classificação descritiva da faixa de valor do pedido.'
        when nome_coluna = 'total_vendas' then 'Contagem total de pedidos distintos realizados.'
        when nome_coluna = 'total_itens_vendidos' then 'Soma volumétrica total de itens entregues.'
        when nome_coluna = 'receita_total' then 'Faturamento bruto acumulado por produto (Gold).'
        when nome_coluna = 'ticket_medio' then 'Valor médio de faturamento capturado por pedido.'
        when nome_coluna like '%_at' or nome_coluna like '%_processed_at' then 'Metadata de auditoria técnica do processamento dbt.'
        else 'Coluna técnica ou de auditoria sistemática.'
    end as definicao_negocio,
    current_timestamp as _generated_at
from schema_info
order by camada, nome_tabela, nome_coluna
