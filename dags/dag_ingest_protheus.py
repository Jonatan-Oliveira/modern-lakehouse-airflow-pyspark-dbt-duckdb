# dags/dag_ingest_protheus.py
from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta
import os

# Padrão Moderno: Importa o motor de tarefas granular do ERP
from task_groups.ingest_protheus import protheus_ingestion_task_group

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'ingest_protheus_erp_granular',
    default_args=default_args,
    description='Padrão PROFISSIONAL Moderno: Ingestão Granular por Objeto (ERP)',
    schedule_interval='@daily',
    catchup=False,
    tags=['protheus', 'erp', 'silver']
) as dag:

    start = EmptyOperator(task_id='start')

    # --- INJEÇÃO DAS TAREFAS (TASK GROUP) ---
    tg_protheus = protheus_ingestion_task_group(dag)

    end = EmptyOperator(task_id='end')

    # Fluxo Master: Start -> Grupo -> End
    start >> tg_protheus >> end
