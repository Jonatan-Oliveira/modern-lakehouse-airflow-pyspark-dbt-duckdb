# mock_protheus_api.py
# Simulação da API do Protheus p/ Faturamento (Fluxo Padrão Moderno)

import pandas as pd
import os
from datetime import datetime

PATH_BRONZE = "/opt/airflow/data/bronze/protheus"

def mock_ingestion():
    print("## Simulando Ingestão: API Protheus -> Bronze...")
    
    # Criando dados fictícios de faturamento reais
    data = {
        'id_nota': ['NF101', 'NF102', 'NF103', 'NF104', 'NF105'],
        'serie': ['A', 'A', 'B', 'A', 'B'],
        'cod_cliente': ['CL01', 'CL02', 'CL01', 'CL03', 'CL02'],
        'data_emissao': ['2026-03-01', '2026-03-02', '2026-03-05', '2026-03-10', '2026-03-15'],
        'valor_bruto': [5000.0, 1200.0, 3000.0, 450.0, 8000.0],
        'imposto_aliquota': [0.12, 0.12, 0.18, 0.12, 0.18],
        'vendedor': ['V01', 'V01', 'V02', 'V03', 'V02']
    }
    
    df = pd.DataFrame(data)
    os.makedirs(PATH_BRONZE, exist_ok=True)
    df.to_csv(f"{PATH_BRONZE}/faturamento_protheus.csv", index=False, sep=";")
    print(f"## Faturamento Protheus salvo em: {PATH_BRONZE}/faturamento_protheus.csv")

if __name__ == "__main__":
    mock_ingestion()
