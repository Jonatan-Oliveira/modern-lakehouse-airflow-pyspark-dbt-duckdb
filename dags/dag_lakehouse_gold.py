# dags/dag_lakehouse_gold.py
from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta
import os

# Padrão Moderno: Importa o motor da camada final Gold
from task_groups.gold_cycle import gold_cycle_task_group

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

from airflow.sensors.external_task import ExternalTaskSensor

with DAG(
    'lakehouse_gold_master_cycle',
    default_args=default_args,
    description='Padrão PROFISSIONAL Moderno: Consolidação dbt e Governança Gold',
    schedule_interval='@daily',
    catchup=False,
    tags=['gold', 'dbt', 'governance']
) as dag:

    # --- SENSORES: ESPERAR O SUCESSO DAS SILVERS ---
    # Nota: Em Airflow, os sensores funcionam melhor quando as DAGs têm o mesmo horário (ex: @daily às 00:00).
    wait_protheus = ExternalTaskSensor(
        task_id='wait_silver_protheus',
        external_dag_id='ingest_protheus_erp_granular',
        external_task_id=None, # Espera a conclusão de toda a DAG
        allowed_states=['success'],
        check_existence=True, # Falha se a DAG não existir
        poke_interval=60,     # Verifica de 1 em 1 min
        timeout=3600          # Espera até 1 hora
    )

    wait_salesforce = ExternalTaskSensor(
        task_id='wait_silver_salesforce',
        external_dag_id='ingest_salesforce_crm_granular',
        external_task_id='end',
        allowed_states=['success'],
        check_existence=True,
        poke_interval=120,
        timeout=7200
    )

    wait_sharepoint = ExternalTaskSensor(
        task_id='wait_silver_sharepoint',
        external_dag_id='ingest_sharepoint_metas',
        external_task_id='end',
        allowed_states=['success'],
        check_existence=True,
        poke_interval=120,
        timeout=7200
    )

    start = EmptyOperator(task_id='start')

    # --- INJEÇÃO DAS TAREFAS (TASK GROUP FINAL) ---
    tg_gold = gold_cycle_task_group(dag)

    end = EmptyOperator(task_id='end')

    # Fluxo Master: Espera Silvers -> dbt/Sync -> End
    [wait_protheus, wait_salesforce, wait_sharepoint] >> start >> tg_gold >> end
