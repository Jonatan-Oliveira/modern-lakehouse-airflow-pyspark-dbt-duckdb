# 🏗️ Modern Data Lakehouse (Airflow + PySpark + dbt + DuckDB)

[![Apache Airflow](https://img.shields.io/badge/Orchestration-Apache%20Airflow-017CEE?logo=apacheairflow&logoColor=white)](https://airflow.apache.org/)
[![Apache Spark](https://img.shields.io/badge/Processing-PySpark-E25A1C?logo=apachespark&logoColor=white)](https://spark.apache.org/)
[![dbt](https://img.shields.io/badge/Transform-dbt%20Core-FF694B?logo=dbt&logoColor=white)](https://www.getdbt.com/)
[![DuckDB](https://img.shields.io/badge/Engine-DuckDB-FFF000?logo=duckdb&logoColor=black)](https://duckdb.org/)
[![Docker](https://img.shields.io/badge/Containers-Docker%20Compose-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)

> **Implementação completa de um Modern Data Lakehouse sob a Arquitetura Medalhão (Bronze, Silver e Gold)** com ingestão de fontes transacionais heterogêneas (Salesforce CRM, Protheus ERP e SharePoint), processamento distribuído com **PySpark**, transformações analíticas e testes de qualidade com **dbt Core** e engine analítica local de alta performance com **DuckDB**.

---

## 🏛️ Arquitetura do Lakehouse

```mermaid
flowchart LR
    subgraph Fontes["Origens Transacionais"]
        SF[Salesforce CRM]
        PR[Protheus ERP]
        SP[SharePoint Metas]
    end

    subgraph Ingestao["Orquestração (Airflow DAGs)"]
        DAG1[dag_ingest_salesforce]
        DAG2[task_groups / ERP]
        DAG3[dag_data_governance]
    end

    subgraph Medalhao["Camadas Lakehouse (DuckDB / Parquet)"]
        Bronze[("🥉 Bronze\n(Dados Raw)")]
        Silver[("🥈 Silver\n(PySpark Cleansing)")]
        Gold[("🥇 Gold\n(dbt Data Marts)")]
    end

    SF --> DAG1 --> Bronze
    PR --> DAG2 --> Bronze
    SP --> Ingestao --> Bronze

    Bronze -->|PySpark Jobs| Silver
    Silver -->|dbt Core SQL Models| Gold
    Gold -->|DuckDB Engine| Analytics[Dashboards & Consultas Analíticas]
```

---

## 📂 Estrutura do Repositório

```bash
modern-lakehouse-airflow-pyspark-dbt-duckdb/
├── dags/                         # Orquestração de Pipelines (Apache Airflow)
│   ├── config/                   # Parâmetros centrais, retentativas e metadata
│   ├── task_groups/              # Grupos modulares (Salesforce, Protheus, SharePoint)
│   ├── dag_ingest_salesforce.py  # Ingestão de CRM
│   ├── dag_lakehouse_gold.py     # Ciclo de modelagem dbt (Camada Gold)
│   └── dag_data_governance.py    # Auditoria de integridade e qualidade
├── spark_jobs/                   # Motores de Processamento (PySpark)
│   ├── ingest_vendas.py          # Processamento e tipagem de vendas
│   └── data_quality_report.py    # Geração de relatórios de governança
├── dbt_project/                  # Camada Semântica & Transformação (dbt Core)
│   ├── models/                   # Modelos dimensionais e marts analíticos
│   └── profiles.yml              # Conexão otimizada com DuckDB
├── docker/                       # Infraestrutura Local de Contêineres
│   ├── docker-compose.yml        # Cluster Airflow local
│   └── .env.example              # Exemplo seguro de variáveis de ambiente
└── GUIDE_LAKEHOUSE_OPERATIONS.md # Manual de operações do Lakehouse
```

---

## 🚀 Como Executar Localmente

### 1. Pré-requisitos
* Docker e Docker Compose instalados
* Python 3.10+

### 2. Configuração e Subida dos Contêineres

```bash
# 1. Clonar o repositório
git clone https://github.com/Jonatan-Oliveira/modern-lakehouse-airflow-pyspark-dbt-duckdb.git
cd modern-lakehouse-airflow-pyspark-dbt-duckdb

# 2. Configurar variáveis de ambiente a partir do exemplo
cp docker/.env.example docker/.env

# 3. Subir o ambiente Airflow via Docker Compose
cd docker
docker-compose up -d
```

Acesse a interface web do Airflow em: `http://localhost:8080` (Usuário: `airflow` / Senha: `airflow`).

---

## 👨‍💻 Autor

**Jonatan Oliveira**  
*Lead / Senior AI & Data Platform Engineer*  
- [Perfil no LinkedIn](https://www.linkedin.com/in/jonatan-oliveira-pereira/)  
- [Portfólio & Contatos](https://linktr.ee/JonatanOliveira)
