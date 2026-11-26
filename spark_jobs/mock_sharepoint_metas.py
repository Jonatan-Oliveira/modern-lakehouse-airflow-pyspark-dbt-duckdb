# spark_jobs/mock_sharepoint_metas.py
import os
import shutil

# Simulação de Extração de SharePoint -> Bronze
SOURCE_LANDING = "/opt/airflow/data/bronze/sharepoint/metas/braveo_metas_igi.csv"
BRONZE_FINAL = "/opt/airflow/data/bronze/sharepoint/metas/braveo_metas_igi.csv"

def extract_sharepoint():
    print("## Iniciando Extração do SharePoint (Simulado)...")
    
    if os.path.exists(SOURCE_LANDING):
        print(f"## Sucesso: Arquivo de Metas localizado em {SOURCE_LANDING}.")
        # Aqui no futuro ficaria o código de download via API do Graph
        print("## Meta-dados do SharePoint Validados.")
    else:
        print(f"## AVISO: Arquivo não encontrado em {SOURCE_LANDING}. Verifique a origem.")

if __name__ == "__main__":
    extract_sharepoint()
