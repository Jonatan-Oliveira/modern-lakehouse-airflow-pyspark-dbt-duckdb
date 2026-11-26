# mock_salesforce_clientes.py
import pandas as pd
import os

PATH_BRONZE = "/opt/airflow/data/bronze"

def mock_clientes():
    print("## Simulando Ingestão Salesforce: Clientes -> Bronze...")
    # Dados fictícios de clientes
    data = {
        'id_cliente': ['CL01', 'CL02', 'CL03', 'CL04', 'CL05'],
        'nome_cliente': ['Empresa A', 'Empresa B', 'Empresa C', 'Empresa D', 'Empresa E'],
        'segmento': ['Retail', 'Tech', 'Retail', 'Education', 'Tech'],
        'regiao': ['Sudeste', 'Sul', 'Sudeste', 'Nordeste', 'Sul']
    }
    df = pd.DataFrame(data)
    os.makedirs(PATH_BRONZE, exist_ok=True)
    df.to_csv(f"{PATH_BRONZE}/clientes_crm.csv", index=False, sep=";")
    print("## Clientes Salesforce salvos em Bronze.")

if __name__ == "__main__":
    mock_clientes()
