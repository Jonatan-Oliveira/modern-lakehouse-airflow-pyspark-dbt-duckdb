# task_groups/ingest_protheus.py
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator

SPARK_JOB_DIR = "/opt/airflow/spark_jobs"

def protheus_ingestion_task_group(dag):
    with TaskGroup(group_id='ingestion_protheus', dag=dag) as tg:
        
        # --- BRONZE ---
        task_ext_faturamento = BashOperator(
            task_id='extract_faturamento_protheus',
            bash_command=f"python {SPARK_JOB_DIR}/mock_protheus_api.py"
        )

        # --- SILVER ---
        task_sil_faturamento = BashOperator(
            task_id='silver_faturamento_protheus',
            bash_command=f"python {SPARK_JOB_DIR}/process_protheus_faturamento.py"
        )

        task_ext_faturamento >> task_sil_faturamento

    return tg
