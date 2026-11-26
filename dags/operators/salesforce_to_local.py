from airflow.models.baseoperator import BaseOperator
from hooks.salesforce import SalesforceHook
import os
import pandas as pd

class SalesforceToLocalOperator(BaseOperator):
    """
    Operador que busca dados do Salesforce via Hook e salva na pasta /data/bronze/
    """
    def __init__(self, 
                 salesforce_conn_id: str,
                 query: str,
                 dest_path: str,
                 **kwargs):
        super().__init__(**kwargs)
        self.salesforce_conn_id = salesforce_conn_id
        self.query = query
        self.dest_path = dest_path

    def execute(self, context):
        self.log.info(f"Iniciando extração do Salesforce: {self.query}")
        
        hook = SalesforceHook(salesforce_conn_id=self.salesforce_conn_id)
        df = hook.get_data(self.query)
        
        # Garante o diretório de destino
        dir_name = os.path.dirname(self.dest_path)
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
        
        # Salva localmente (equivalente à recepção do dado bruto no Lake)
        df.to_csv(self.dest_path, index=False)
        self.log.info(f"Dados salvos com sucesso em: {self.dest_path}")
        
        return self.dest_path
