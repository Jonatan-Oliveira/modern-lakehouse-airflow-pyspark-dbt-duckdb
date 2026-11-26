# dags/utils/dag.py
from airflow.exceptions import AirflowException
import json
import os
import sys

# Pega os parâmetros do Projeto
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from config.project_params import DATA_DIR

def dq_gate_from_json(table_list):
    """Lê os resultados da Auditoria e bloqueia a DAG se houver falha (O Portão de Ferro)."""
    print(f"## [DQ GATE] Iniciando Auditoria Técnica para: {table_list}")
    
    any_fail = False
    fail_details = []

    for obj in table_list:
        file_path = f"{DATA_DIR}/governance/dq_results/{obj}.json"
        
        if not os.path.exists(file_path):
            print(f"⚠️ [DQ GATE] {obj} -> Resultado não encontrado! (Ignorando...)")
            continue
            
        with open(file_path, "r") as f:
            res = json.load(f)
            
        if res.get("status") == "🔴 ALERTA!":
            any_fail = True
            fail_details.append(f"{obj} (Dup: {res.get('dup_count')}, Null: {res.get('null_count')})")
            print(f"❌ [DQ GATE] {obj} -> FAIL!")
        else:
            print(f"✅ [DQ GATE] {obj} -> PASS")

    if any_fail:
        msg = f"Auditoria de Qualidade FALHOU para: {', '.join(fail_details)}. Carga BLOQUEADA."
        raise AirflowException(msg)
    
    print("🚀 [DQ GATE] Todas as tabelas aprovadas! Liberando Gold Layer.")
    return True
