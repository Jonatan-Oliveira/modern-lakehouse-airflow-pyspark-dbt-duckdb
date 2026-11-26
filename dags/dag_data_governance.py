# dags/dag_data_governance.py
from airflow.decorators import dag
from airflow.operators.bash import BashOperator
from datetime import datetime
from config.project_params import DEFAULT_ARGS, SPARK_JOBS_DIR

from airflow.sensors.external_task import ExternalTaskSensor

@dag(
    dag_id='lakehouse_governance_report',
    default_args=DEFAULT_ARGS,
    schedule_interval='@daily', # Alinhado com as outras para o sensor funcionar
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['moderno-lakehouse', 'governance', 'quality']
)
def governance_dag():

    # --- ESPERAR GOLD ---
    wait_gold = ExternalTaskSensor(
        task_id='wait_gold_layer',
        external_dag_id='lakehouse_gold_master_cycle',
        external_task_id=None, # Espera a conclusão de toda a DAG Gold
        allowed_states=['success'],
        check_existence=True,
        poke_interval=60,
        timeout=3600
    )

    # --- GOVERNANÇA (Relatório de Qualidade) ---
    task_report = BashOperator(
        task_id='generate_quality_report',
        bash_command=f"python {SPARK_JOBS_DIR}/data_quality_report.py"
    )

    wait_gold >> task_report

dag = governance_dag()
