# dags/task_groups/ingest_protheus.py
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator

SPARK_JOB_DIR = "/opt/airflow/spark_jobs"

def protheus_ingestion_task_group(dag):
    # Grupo Pai: Protheus
    with TaskGroup(group_id='protheus_full_cycle', dag=dag) as tg_main:
        
        # --- SUBGRUPO BRONZE ---
        with TaskGroup(group_id='bronze') as tg_bronze:
            task_ext_faturamento = BashOperator(
                task_id='bronze_extract_faturamento_protheus',
                bash_command=f"python {SPARK_JOB_DIR}/mock_protheus_api.py"
            )

        # --- SUBGRUPO SILVER ---
        with TaskGroup(group_id='silver') as tg_silver:
            task_sil_faturamento = BashOperator(
                task_id='silver_refine_faturamento_protheus',
                bash_command=f"python {SPARK_JOB_DIR}/process_protheus_faturamento.py"
            )

        tg_bronze >> tg_silver

    return tg_main
