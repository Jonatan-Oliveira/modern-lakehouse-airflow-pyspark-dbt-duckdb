# sync_dbeaver_views.py
# Automador de Governança: Mapeia Bronze (CSV) + Silver/Gold (Parquet)
# Sincroniza o DBeaver automaticamente TRADUZINDO caminhos para o Windows

import duckdb
import glob
import os

DB_PATH = "/opt/airflow/data/moderno_lakehouse_dbt.duckdb"
BASE_DATA_DIR = "/opt/airflow/data"

# MAPEAMENTO DE TRADUÇÃO (Do Docker para o Windows)
# IMPORTANTE: Se o seu caminho no Windows mudar, altere aqui!
WINDOWS_PREFIX = "C:/Users/Windows 11/Documents/moderno_datalakehouse/data"
DOCKER_PREFIX = "/opt/airflow/data"

def translate_path(docker_path):
    # Troca o prefixo do Docker pelo do Windows para o DBeaver entender
    return docker_path.replace(DOCKER_PREFIX, WINDOWS_PREFIX).replace("\\", "/")

def sync_views():
    print(f"## Iniciando Sincronização MASTER (Windows-Sync) no banco: {DB_PATH}")
    
    try:
        con = duckdb.connect(DB_PATH)
    except Exception as e:
        print(f"## AVISO: Banco trancado pelo DBeaver. {e}")
        return

    camadas = ['bronze', 'silver', 'gold']
    
    for camada in camadas:
        caminho_camada = os.path.join(BASE_DATA_DIR, camada)
        
        # Mapeamento Bronze (CSV)
        if camada == 'bronze':
            for csv_path in glob.glob(f"{caminho_camada}/**/*.csv", recursive=True):
                table_name = os.path.basename(csv_path).replace('.csv', '')
                view_name = f"bronze.view_{table_name}"
                
                # Tradução do caminho para o Windows
                win_path = translate_path(csv_path)
                
                try:
                    con.execute("CREATE SCHEMA IF NOT EXISTS bronze")
                    # FORÇA O REFRESH DO ZERO (DROP + CREATE)
                    con.execute(f"DROP VIEW IF EXISTS {view_name}")
                    con.execute(f"CREATE VIEW {view_name} AS SELECT * FROM read_csv_auto('{win_path}', all_varchar=True)")
                    print(f"## View Bronze (Win) Refatorada: {view_name}")
                except Exception as e:
                    print(f"## Falha na view bronze {view_name}: {e}")

        # Mapeamento Silver/Gold (Parquet)
        else:
            for parquet_path in glob.glob(f"{caminho_camada}/**/*.parquet", recursive=True):
                table_name = os.path.basename(parquet_path).replace('.parquet', '')
                
                if "_complementar_" in table_name or "_parte_" in table_name:
                    continue
                    
                view_name = f"{camada}.view_{table_name}"
                
                # Tradução do caminho para o Windows
                win_path = translate_path(parquet_path)
                
                try:
                    con.execute(f"CREATE SCHEMA IF NOT EXISTS {camada}")
                    # FORÇA O REFRESH DO ZERO (DROP + CREATE)
                    con.execute(f"DROP VIEW IF EXISTS {view_name}")
                    con.execute(f"CREATE VIEW {view_name} AS SELECT * FROM read_parquet('{win_path}')")
                    print(f"## View {camada.capitalize()} (Win) Refatorada: {view_name}")
                except Exception as e:
                    print(f"## Falha na view {camada} {view_name}: {e}")

    con.close()
    print("## Sincronização MASTER (Windows-Sync) Concluída! 🏁🥇")

if __name__ == "__main__":
    sync_views()
