# spark_jobs/mock_salesforce_vendas.py
import os
import pandas as pd
from datetime import datetime

# Caminho correto dentro do Docker
OUTPUT_PATH = "/opt/airflow/data/bronze/vendas_crm.csv"

def generate_new_sales():
    print("## Gerando Amostragem de Abril/2026 para Salesforce...")
    
    data = {
        "id_venda": ["V010", "V011", "V012"],
        "data_venda": ["2026-04-01", "2026-04-05", "2026-04-10"],
        "produto": ["Consultoria BI", "Licença Lakehouse", "Treinamento dbt"],
        "quantidade": [1, 2, 1],
        "valor_total": [25000.00, 50000.00, 15000.00],
        "origem": ["Salesforce", "Salesforce", "Salesforce"]
    }
    
    df = pd.DataFrame(data)
    # Padrão Moderno: Delimitador ;
    df.to_csv(OUTPUT_PATH, index=False, sep=';')
    print(f"## Sucesso: {len(data['id_venda'])} novas vendas salvas em Bronze.")

if __name__ == "__main__":
    generate_new_sales()
