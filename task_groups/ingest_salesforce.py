# task_groups/ingest_salesforce.py
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator
import os

SPARK_JOB_DIR = "/opt/airflow/spark_jobs"

def salesforce_ingestion_task_group(dag):
    with TaskGroup(group_id='ingestion_salesforce', dag=dag) as tg:
        
        # --- BRONZE ---
        task_ext_vendas = BashOperator(
            task_id='extract_vendas',
            bash_command=f"python {SPARK_JOB_DIR}/mock_salesforce_vendas.py"
        )

        task_ext_clientes = BashOperator(
            task_id='extract_clientes',
            bash_command=f"python {SPARK_JOB_DIR}/mock_salesforce_clientes.py"
        )

        # --- SILVER ---
        task_sil_vendas = BashOperator(
            task_id='silver_vendas',
            bash_command=f"python {SPARK_JOB_DIR}/ingest_vendas.py --object vendas"
        )

        task_sil_clientes = BashOperator(
            task_id='silver_clientes',
            bash_command=f"python {SPARK_JOB_DIR}/ingest_vendas.py --object clientes"
        )

        # Fluxo interno do grupo
        task_ext_vendas >> task_sil_vendas
        task_ext_clientes >> task_sil_clientes

    return tg
