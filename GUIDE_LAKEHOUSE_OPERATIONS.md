# 🏢 Guia Maestro de Operações: Moderno Lakehouse

Este documento contém o passo a passo absoluto para manter, rodar e expandir o seu Lakehouse Modular.

---

## 🏛️ 1. A Arquitetura em Camadas

O dado flui por três estágios de refino, garantindo alta performance e governança:

1.  **📦 BRONZE (Raw Data)**: Dados brutos em **CSV** (Salesforce, Protheus API e SharePoint).
2.  **⚡ SILVER (Cleansing)**: Processamento ultra-rápido via **Spark (Parquet)**. Removemos nulos, padronizamos datas e convertemos tipos.
3.  **💎 GOLD (Business Analytics)**: Camada final em **Parquet (Modelagem Estrela)**. Segue o padrão **Moderno Modular**, onde tabelas complexas (Faturamento/Pedido) são divididas em 2 a 5 partes para facilitar a manutenção.

---

## 🚀 2. Ritual de Execução (Fluxo da DAG)

A sua esteira de dados é controlada pelo **Airflow**.

### **Como rodar:**
1.  Acessem o Airflow em: `http://localhost:8080`.
2.  Ative o Switch (DAG Run) da DAG `moderno_datalakehouse_pipeline`.
3.  Aguarde o fluxo completo (Verde).

### **Regra de Ouro (Shadow Mirroring):**
Devido ao DuckDB ser um banco de arquivo único, o Airflow processa tudo em uma área temporária (`/tmp/`) para **não travar o seu DBeaver**. O dado final é salvo fisicamente nos arquivos Parquet na pasta `data/`.

---

## 📊 3. Sincronização MASTER com o DBeaver (Windows)

Como o Airflow roda em Linux (Docker) e o DBeaver em Windows, as **Views** no DBeaver precisam de caminhos traduzidos (`C:/Users/...`).

### **Script de Mapeamento (Rode no DBeaver se criar tabelas novas):**

Sempre que adicionar um modelo novo no dbt ou quiser restaurar o banco do zero:
1.  Abra o DBeaver.
2.  Execute este Bloco SQL:

```sql
-- 1. BRONZE (CSV)
CREATE SCHEMA IF NOT EXISTS bronze;
FOR f IN (SELECT name FROM glob('C:/Users/Windows 11/Documents/moderno_datalakehouse/data/bronze/**/*.csv'))
LOOP
    EXECUTE 'CREATE OR REPLACE VIEW bronze.view_' || replace(replace(f.name, '.csv', ''), ' ', '_') || 
            ' AS SELECT * FROM read_csv_auto(''' || f.name || ''', all_varchar=True)';
END LOOP;

-- 2. SILVER (Spark)
CREATE SCHEMA IF NOT EXISTS silver;
FOR f IN (SELECT name FROM glob('C:/Users/Windows 11/Documents/moderno_datalakehouse/data/silver/**/*.parquet'))
LOOP
    EXECUTE 'CREATE OR REPLACE VIEW silver.view_' || replace(replace(f.name, '.parquet', ''), ' ', '_') || 
            ' AS SELECT * FROM read_parquet(''' || f.name || ''')';
END LOOP;

-- 3. GOLD (dbt)
CREATE SCHEMA IF NOT EXISTS gold;
FOR f IN (SELECT name FROM glob('C:/Users/Windows 11/Documents/moderno_datalakehouse/data/gold/**/*.parquet'))
LOOP
    IF (f.name NOT LIKE '%_complementar_%' AND f.name NOT LIKE '%_parte_%') THEN
        EXECUTE 'CREATE OR REPLACE VIEW gold.view_' || replace(replace(f.name, '.parquet', ''), ' ', '_') || 
                ' AS SELECT * FROM read_parquet(''' || f.name || ''')';
    END IF;
END LOOP;
```

---

## 🧶 4. Filosofia Moderno Lakehouse

### **Modularização de Tabelas Fato:**
Diferente de projetos básicos, aqui não usamos um arquivo SQL gigante.
*   **Partes Técnicas**: `fato_faturamento_complementar_parte_1.sql` (Ex: Impostos), `..._parte_2.sql` (Ex: Devoluções).
*   **Fato Final**: `fato_faturamento.sql` apenas consolida essas partes (Union All / Join).
*   **Governança**: O Glossário Inteligente ignora automaticamente as "Partes" e mostra apenas o dado limpo para o BI.

---

## 🛡️ 5. Resolução de Problemas (Troubleshooting)

*   **IO Error (Path Linux)**: Se o erro apontar para `/opt/airflow/...`, significa que você precisa rodar o **Script de Sincronização** acima no DBeaver para atualizar para o caminho do Windows.
*   **Permission Denied (Lock)**: Se a DAG falhar no final no Airflow, certifique-se de que o DBeaver está em **"Conexão somente-leitura"** ou **Desconectado**.

---
*Gerado automaticamente pelo Data Engineer AI - 🏅 2026*
