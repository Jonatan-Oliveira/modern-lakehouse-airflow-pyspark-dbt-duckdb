# 📖 Glossário de Negócio e Dicionário de Dados

Este documento serve como o repositório central de termos de negócio e definições técnicas do **Moderno Data Lakehouse**, seguindo o padrão de governança do projeto.

---

## 🏢 Entidades de Negócio

### 🛒 Vendas (Sales)
Representa toda transação comercial realizada pela empresa, consolidando as vendas vindas do ERP (via CSV) e as oportunidades fechadas no CRM (Salesforce).

*   **Regra de Ouro**: O `valor_total` sempre deve ser o produto da `quantidade` pelo `valor` unitário.
*   **Frequência de Carga**: Diária (Batch).

---

## 📊 Dicionário de Dados (Principais Tabelas)

### 1. Camada Silver: `silver_vendas`
Tabela unificada com o histórico completo de transações.

| Campo | Definição de Negócio | Tipo | Comentário |
| :--- | :--- | :--- | :--- |
| `id_venda` | Identificador único da transação. | Inteiro | Chave primária. |
| `cliente` | Nome do cliente que efetuou a compra. | String | |
| `produto` | SKU / Nome do item comercializado. | String | |
| `valor_total` | Montante financeiro total da linha de venda. | Decimal | Monetário (BRL). |
| `origem` | Fonte original (CRM ou CSV). | String | Usado para auditoria de origem. |

### 2. Camada Gold: `fato_vendas_performance`
Agregado final para consumo em Dashboards de BI.

| Indicador | Regra de Cálculo | Importância |
| :--- | :--- | :--- |
| **Receita Total** | `SUM(valor_total)` | KPI Principal de Faturamento. |
| **Ticket Médio** | `AVG(valor_total)` | Eficiência de venda por produto. |
| **Volumetria** | `SUM(quantidade)` | Escala de saída de estoque. |

---

## 🛡️ Governança e Qualidade
Seguindo os axiomas de governança:
1.  **Integridade**: Nenhuma venda pode existir sem um `produto` associado.
2.  **Auditabilidade**: Toda linha possui a coluna `_processed_at` para rastreio.
3.  **Transparência**: O Lineage Graph (disponível no dbt docs) mostra a origem amigável de cada dado.

---
*✨ Este glossário é atualizado automaticamente via metadados do dbt.*
