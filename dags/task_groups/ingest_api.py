from airflow.utils.task_group import TaskGroup
from operators.salesforce_to_local import SalesforceToLocalOperator
import os

def create_ingest_group(dag, salesforce_conn_id: str):
    """
    Cria um grupo de tarefas para ingestão das APIs de origem.
    """
    with TaskGroup(group_id="ingestion_bronze", dag=dag) as tg:
        
        # Simula a extração de Vendas do Salesforce
        extract_sales_crm = SalesforceToLocalOperator(
            task_id="extract_salesforce_vendas",
            salesforce_conn_id=salesforce_conn_id,
            query="SELECT * FROM v_vendas_crm",
            dest_path="/opt/airflow/data/bronze/vendas_crm.csv"
        )
        
        # Simula a extração de Clientes do Salesforce
        extract_customers_crm = SalesforceToLocalOperator(
            task_id="extract_salesforce_clientes",
            salesforce_conn_id=salesforce_conn_id,
            query="SELECT * FROM v_clientes_crm",
            dest_path="/opt/airflow/data/bronze/clientes_crm.csv"
        )
        
        # Paraleliza as extrações do grupo
        [extract_sales_crm, extract_customers_crm]
        
    return tg
