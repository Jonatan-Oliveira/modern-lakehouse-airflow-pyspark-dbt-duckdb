from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime
from config.project_params import DEFAULT_ARGS

# Padrão Moderno: Importa o motor de tarefas isolado
from task_groups.ingest_salesforce import salesforce_ingestion_task_group

with DAG(
    'ingest_salesforce_crm_granular',
    default_args={**DEFAULT_ARGS, 'start_date': datetime(2024, 1, 1)},
    description='Padrão PROFISSIONAL Moderno: Ingestão Granular por Objeto',
    schedule_interval='@daily',
    catchup=False,
    tags=['moderno-lakehouse', 'salesforce', 'crm']
) as dag:

    start = EmptyOperator(task_id='start')

    # --- INJEÇÃO DAS TAREFAS (TASK GROUP) ---
    tg_salesforce = salesforce_ingestion_task_group(dag)

    end = EmptyOperator(task_id='end')

    # Fluxo Master: Start -> Grupo -> End
    start >> tg_salesforce >> end
