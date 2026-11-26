# ingest_vendas.py
# Engenharia de Vendas: Bronze -> Silver (Salesforce/CSV)
# Transforma dados brutos em Parquet Silver otimizado

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
import os

import argparse
import sys

# Adiciona o diretório de DAGs ao path para pegar as configs
sys.path.append("/opt/airflow/dags")
from config.project_params import TABLE_METADATA, DATA_DIR

def run_ingestion():
    # 0. Parsing de Argumentos
    parser = argparse.ArgumentParser()
    parser.add_argument("--object", help="Entidade: vendas, metas, etc", default="vendas")
    parser.add_argument("--module", help="Origem: crm, protheus, sharepoint", default="crm")
    args = parser.parse_args()

    spark = SparkSession.builder \
        .appName(f"Moderno Lakehouse: {args.object.capitalize()} Silver") \
        .getOrCreate()

    # Define o arquivo fonte (Bronze) baseado no módulo e objeto
    if args.module == "sharepoint":
        BRONZE_PATH = f"{DATA_DIR}/bronze/sharepoint/metas/braveo_metas_igi.csv"
        SILVER_PATH = f"{DATA_DIR}/silver/metas_silver"
    elif args.object == "clientes":
        BRONZE_PATH = f"{DATA_DIR}/bronze/clientes_crm.csv"
        SILVER_PATH = f"{DATA_DIR}/silver/clientes_silver"
    else:
        # Padrão: Vendas do Módulo (crm/protheus/etc)
        BRONZE_PATH = f"{DATA_DIR}/bronze/vendas_{args.module}.csv"
        SILVER_PATH = f"{DATA_DIR}/silver/vendas_silver"

    if not os.path.exists(BRONZE_PATH):
        print(f"## ERRO: Arquivo {BRONZE_PATH} não encontrado!")
        spark.stop()
        return

    print(f"## Processando {args.object} via Módulo {args.module}...")
    
    # 1. Leitura Dinâmica
    df = spark.read.option("header", "true") \
                   .option("delimiter", ";") \
                   .option("inferSchema", "true") \
                   .csv(BRONZE_PATH)

    # 2. Transformação Dinâmica baseada no Metadata do Projeto
    meta = TABLE_METADATA.get(args.object, {})
    df_clean = df.withColumn("_processed_at", F.current_timestamp())

    # Cast de Numéricos
    for col in meta.get("numeric_cols", []):
        if col in df_clean.columns:
            df_clean = df_clean.withColumn(col, F.col(col).cast("double"))

    # Cast de Datas
    for col in meta.get("date_cols", []):
        if col in df_clean.columns:
            df_clean = df_clean.withColumn(col, F.to_date(F.col(col)))

    # Garante Colunas Obrigatórias (SÓ PARA VENDAS CRM)
    if args.object == "vendas" and args.module == "crm":
        for col in meta.get("required_cols", []):
            if col not in df_clean.columns:
                df_clean = df_clean.withColumn(col, F.lit("Desconhecido"))
            else:
                df_clean = df_clean.withColumn(col, F.coalesce(F.col(col), F.lit("Desconhecido")))

    # 3. Escrita Governada
    os.makedirs(SILVER_PATH, exist_ok=True)
    df_clean.write.mode("overwrite").parquet(SILVER_PATH)
    
    print(f"## {args.object.capitalize()} Silver salva com perfeição em: {SILVER_PATH}")
    spark.stop()

if __name__ == "__main__":
    run_ingestion()

if __name__ == "__main__":
    run_ingestion()
