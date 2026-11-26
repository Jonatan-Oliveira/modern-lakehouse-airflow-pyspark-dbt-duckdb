# config/project_params.py
import os
from datetime import timedelta

# --- Configurações de Paths ---
BASE_PATH = "/opt/airflow"
DATA_DIR = f"{BASE_PATH}/data"
SPARK_JOBS_DIR = f"{BASE_PATH}/spark_jobs"

BRONZE_DIR = f"{DATA_DIR}/bronze"
SILVER_DIR = f"{DATA_DIR}/silver"
GOLD_DIR = f"{DATA_DIR}/gold"

# --- Configurações de Airflow ---
DEFAULT_OWNER = "Data Engineer"
RETRY = 2
TIME_TRY = 5  # Minutos

DEFAULT_ARGS = {
    'owner': DEFAULT_OWNER,
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': RETRY,
    'retry_delay': timedelta(minutes=TIME_TRY),
}

# --- Metadata de Objetos (Padrão Moderno) ---
# Aqui centralizamos o campo e tipos de cada tabela
TABLE_METADATA = {
    "vendas": {
        "numeric_cols": ["quantidade", "valor_total"],
        "date_cols": ["data_venda"],
        "required_cols": ["vendedor", "cliente"]
    },
    "metas": {
        "numeric_cols": [" denominador_igi "],
        "date_cols": [],
        "required_cols": []
    }
}
