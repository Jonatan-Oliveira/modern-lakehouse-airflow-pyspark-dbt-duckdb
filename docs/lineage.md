# 🧬 Linhagem de Dados (Data Lineage) - Moderno Lakehouse

Este documento descreve o fluxo de vida do dado desde a origem até a camada de decisão Gold.

## 🔀 1. Fluxo Salesforce (CRM)
1. **Bronze**: `mock_salesforce_vendas.py` -> `vendas_crm.csv` (Raw)
2. **Silver**: `ingest_vendas.py --object vendas --module crm` -> `vendas_silver` (Parquet)
3. **Gold**: `silver_vendas.sql` -> `fato_atingimento_metas.sql` (Calculado)

## 🔀 2. Fluxo SharePoint (Metas)
1. **Bronze**: `mock_sharepoint_metas.py` -> `braveo_metas_igi.csv` (Raw)
2. **Silver**: `ingest_vendas.py --object metas --module sharepoint` -> `metas_silver` (Parquet)
3. **Gold**: `silver_metas_fill_rate.sql` -> `fato_atingimento_metas.sql` (Calculado)

## 🔀 3. Auditoria de Qualidade (DQ)
- **Engine**: `data_quality_report.py`
- **Config**: `data_quality_config.py`
- **Execução**: Pós-Silver, pré-visualização.

---
*Status de Governança: ATIVO (Padrão Elite)*
