# dags/task_groups/ingest_sharepoint.py
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator

SPARK_JOB_DIR = "/opt/airflow/spark_jobs"

def sharepoint_ingestion_task_group(dag):
    with TaskGroup(group_id='sharepoint_full_cycle', dag=dag) as tg_main:
        
        # --- BRONZE (Extração/Landing) ---
        with TaskGroup(group_id='bronze') as tg_bronze:
            task_ext_metas = BashOperator(
                task_id='bronze_extract_metas_sharepoint',
                bash_command=f"python {SPARK_JOB_DIR}/mock_sharepoint_metas.py"
            )

        # --- SILVER (Refinamento/Limpeza) ---
        with TaskGroup(group_id='silver') as tg_silver:
            task_sil_metas = BashOperator(
                task_id='silver_refine_metas_pyspark',
                bash_command=f"python {SPARK_JOB_DIR}/ingest_vendas.py --module sharepoint --object metas"
            )

        tg_bronze >> tg_silver

    return tg_main
