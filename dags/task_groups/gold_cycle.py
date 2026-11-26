# gold_cycle.py
# Camada Gold: Orquestração dbt (Padrão Moderno - V.AUTONOMA)
# Correção do argumento extra e ponte de dados blindada.

from airflow.models import TaskInstance
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator
import os

def gold_cycle_task_group(dag): # Removido o argumento extra para bater com a DAG principal!
    # Variável interna para o dbt (Padrão Airflow)
    DBT_PROJECT_DIR = '/opt/airflow/dbt_project'
    
    with TaskGroup(group_id='gold', dag=dag) as gold_group:
        
        # dbt modeling com Túnel de Dados Blindado (ln -sf)
        gold_modeling_dbt = BashOperator(
            task_id='gold_modeling_dbt',
            bash_command=(
                f"cd {DBT_PROJECT_DIR} && "
                "rm -rf data && " 
                "ln -sf /opt/airflow/data data && " # Cria a ponte mágica
                "dbt run --profiles-dir . && "
                "dbt test --profiles-dir ."
            )
        )

    return gold_group
