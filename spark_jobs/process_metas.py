# process_metas.py
# Engenharia de Dados: Bronze -> Silver (Arquivos SharePoint)
# Transforma CSVs de Metas em Parquet de alta performance

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
import os

# Inicializa Spark
spark = SparkSession.builder \
    .appName("Shadow Lakehouse: Metas Silver") \
    .getOrCreate()

# Paths (Dentro do Docker)
BRONZE_METAS_PATH = "/opt/airflow/data/bronze/sharepoint/metas"
SILVER_PATH = "/opt/airflow/data/silver"

def process_metas_igi():
    print("## Processando Metas IGI...")
    df = spark.read.option("header", "true").option("delimiter", ";").csv(f"{BRONZE_METAS_PATH}/braveo_metas_igi.csv")
    
    # Limpa espaços nos nomes das colunas (Tratamento de erro de cabeçalho)
    for col_name in df.columns:
        df = df.withColumnRenamed(col_name, col_name.strip())
    
    # Limpeza e Tipagem (Padrão Moderno)
    df_clean = df.select(
        F.col("ano_mes").cast("string").alias("competencia"),
        F.col("id_investida").cast("string").alias("investida"),
        F.col("numerador_igi").cast("double").alias("valor_meta"),
        F.lit("IGI").alias("tipo_meta"),
        F.current_timestamp().alias("_processed_at")
    )
    
    # Salva na Silver
    os.makedirs(f"{SILVER_PATH}/metas_igi", exist_ok=True)
    df_clean.write.mode("overwrite").parquet(f"{SILVER_PATH}/metas_igi")
    print("## Metas IGI salvas em Silver/Parquet.")

def process_fill_rate():
    print("## Processando Metas Fill Rate...")
    df = spark.read.option("header", "true").option("delimiter", ";").csv(f"{BRONZE_METAS_PATH}/braveo_fill_rate_metas.csv")
    
    # Limpa espaços nos nomes das colunas
    for col_name in df.columns:
        df = df.withColumnRenamed(col_name, col_name.strip())
    
    df_clean = df.select(
        F.col("ano_mes").cast("string").alias("competencia"),
        F.col("investida").cast("string"),
        F.col("valor_projetado_faturado").cast("double").alias("meta_faturamento"),
        F.lit("FILL_RATE").alias("tipo_meta"),
        F.current_timestamp().alias("_processed_at")
    )
    
    os.makedirs(f"{SILVER_PATH}/metas_fill_rate", exist_ok=True)
    df_clean.write.mode("overwrite").parquet(f"{SILVER_PATH}/metas_fill_rate")
    print("## Metas Fill Rate salvas em Silver/Parquet.")

if __name__ == "__main__":
    process_metas_igi()
    process_fill_rate()
    spark.stop()
