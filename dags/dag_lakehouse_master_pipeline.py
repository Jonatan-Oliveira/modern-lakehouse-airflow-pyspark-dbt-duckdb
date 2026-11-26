# dags/dag_lakehouse_master_pipeline.py
from airflow import DAG
from airflow.operators.trigger_dagrun import TriggerDagRunOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta
from config.project_params import DEFAULT_ARGS

# Padrão Mestre de Orquestração (Moderno Lakehouse)
# Esta DAG gerencia o ciclo de vida completo do dado, garantindo a ordem lógica.

with DAG(
    'lakehouse_full_pipeline_master',
    default_args=DEFAULT_ARGS,
    description='Orquestrador Mestre: Ingestão -> Gold -> Governança',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['master', 'orchestration', 'moderno-lakehouse']
) as dag:

    start = EmptyOperator(task_id='start')

    # --- CAMADA SILVER (INGESTÕES) ---
    trigger_protheus = TriggerDagRunOperator(
        task_id='trigger_silver_protheus',
        trigger_dag_id='ingest_protheus_erp_granular',
        execution_date="{{ execution_date }}", # Sincroniza o horário com a Master
        reset_dag_run=True, # Reinicia se já houver uma execução para esta data
        wait_for_completion=True,
        poke_interval=60,
        deferrable=False
    )

    trigger_salesforce = TriggerDagRunOperator(
        task_id='trigger_silver_salesforce',
        trigger_dag_id='ingest_salesforce_crm_granular',
        execution_date="{{ execution_date }}",
        reset_dag_run=True,
        wait_for_completion=True,
        poke_interval=60,
        deferrable=False
    )

    trigger_sharepoint = TriggerDagRunOperator(
        task_id='trigger_silver_sharepoint',
        trigger_dag_id='ingest_sharepoint_metas',
        execution_date="{{ execution_date }}",
        reset_dag_run=True,
        wait_for_completion=True,
        poke_interval=60,
        deferrable=False
    )

    # --- CAMADA GOLD (DBT / MART) ---
    trigger_gold = TriggerDagRunOperator(
        task_id='trigger_gold_cycle',
        trigger_dag_id='lakehouse_gold_master_cycle',
        execution_date="{{ execution_date }}",
        reset_dag_run=True,
        wait_for_completion=True,
        poke_interval=60,
        deferrable=False
    )

    # --- CAMADA GOVERNANÇA (QUALITY REPORT) ---
    trigger_governance = TriggerDagRunOperator(
        task_id='trigger_governance_report',
        trigger_dag_id='lakehouse_governance_report',
        execution_date="{{ execution_date }}",
        reset_dag_run=True,
        wait_for_completion=True,
        poke_interval=60,
        deferrable=False
    )

    end = EmptyOperator(task_id='end')

    # --- FLUXO DE ORQUESTRAÇÃO ---
    # 1. Inicia Ingestões em Paralelo
    start >> [trigger_protheus, trigger_salesforce, trigger_sharepoint]
    
    # 2. Quando TODAS terminarem, dispara a Gold
    [trigger_protheus, trigger_salesforce, trigger_sharepoint] >> trigger_gold
    
    # 3. Quando a Gold terminar, dispara a Governança
    trigger_gold >> trigger_governance >> end
