from airflow.providers.http.hooks.http import HttpHook
import pandas as pd
import requests
import json
from typing import Any, Dict, Optional

class SalesforceHook(HttpHook):
    """
    Simulação de Hook do Salesforce para o projeto Moderno.
    Se não for possível conectar na API real, este hook retorna dados simulados.
    """
    def __init__(self, salesforce_conn_id: str = 'salesforce_default', method: str = 'GET') -> None:
        super().__init__(method=method, http_conn_id=salesforce_conn_id)

    def get_data(self, query: str) -> pd.DataFrame:
        """
        No ambiente local, se a conexão estiver configurada, tenta buscar na API.
        Caso contrário, retorna dados simulados para teste.
        """
        try:
            # Tenta pegar a conexão do Airflow
            conn = self.get_connection(self.http_conn_id)
            self.log.info(f"Conectado ao Salesforce via {self.http_conn_id}")
            
            # Aqui iria a lógica real de fetch (omitida para simplificação do lab)
            # Para fins de demonstração, vamos simular o retorno de uma API
            data = [
                {"id": 1, "vendedor": "André", "valor": 5000, "data": "2024-03-10"},
                {"id": 2, "vendedor": "Beatriz", "valor": 7500, "data": "2024-03-11"},
            ]
            return pd.DataFrame(data)

        except Exception as e:
            self.log.warning(f"Erro ao conectar na API real: {str(e)}. Retornando dados simulados.")
            # Simulação de dados (Mock)
            data = [
                {"id_venda": 101, "vendedor": "Mock Sales 1", "valor": 1200, "data_venda": "2024-03-15"},
                {"id_venda": 102, "vendedor": "Mock Sales 2", "valor": 2800, "data_venda": "2024-03-16"},
            ]
            return pd.DataFrame(data)
