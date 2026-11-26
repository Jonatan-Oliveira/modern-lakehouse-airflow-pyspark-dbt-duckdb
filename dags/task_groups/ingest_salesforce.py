# dags/task_groups/ingest_salesforce.py
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator

SPARK_JOB_DIR = "/opt/airflow/spark_jobs"

def salesforce_ingestion_task_group(dag):
    # Grupo Pai: Salesforce
    with TaskGroup(group_id='salesforce_full_cycle', dag=dag) as tg_main:
        
        # --- SUBGRUPO BRONZE ---
        with TaskGroup(group_id='bronze') as tg_bronze:
            task_ext_vendas = BashOperator(
                task_id='bronze_extract_vendas_salesforce',
                bash_command=f"python {SPARK_JOB_DIR}/mock_salesforce_vendas.py"
            )
            task_ext_clientes = BashOperator(
                task_id='bronze_extract_clientes_salesforce',
                bash_command=f"python {SPARK_JOB_DIR}/mock_salesforce_clientes.py"
            )

        # --- SUBGRUPO SILVER ---
        with TaskGroup(group_id='silver') as tg_silver:
            task_sil_vendas = BashOperator(
                task_id='silver_refine_vendas_salesforce',
                bash_command=f"python {SPARK_JOB_DIR}/ingest_vendas.py --object vendas"
            )
            task_sil_clientes = BashOperator(
                task_id='silver_refine_clientes_salesforce',
                bash_command=f"python {SPARK_JOB_DIR}/ingest_vendas.py --object clientes"
            )

        # Dependência entre as camadas
        tg_bronze >> tg_silver

    return tg_main
