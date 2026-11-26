# process_protheus_faturamento.py
# Engenharia de Faturamento: Bronze -> Silver (Protheus)
# Transforma CSV brutoda API Protheus em Parquet de Alta Performance

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
import os

def run_ingestion():
    spark = SparkSession.builder \
        .appName("Shadow Lakehouse: Protheus Silver") \
        .getOrCreate()

    # Paths (Dentro do Docker)
    BRONZE_PROTHEUS_PATH = "/opt/airflow/data/bronze/protheus/faturamento_protheus.csv"
    SILVER_PROTHEUS_PATH = "/opt/airflow/data/silver/protheus_faturamento"

    if not os.path.exists(BRONZE_PROTHEUS_PATH):
        print(f"## ERRO: Arquivo {BRONZE_PROTHEUS_PATH} não encontrado!")
        spark.stop()
        return

    print(f"## Processando Faturamento Protheus de: {BRONZE_PROTHEUS_PATH}")
    
    # Leitura com delimitador ; (Padrão Moderno)
    df = spark.read.option("header", "true").option("delimiter", ";").csv(BRONZE_PROTHEUS_PATH)

    # Limpeza e Normalização (Padrão Moderno)
    df_clean = df.select(
        F.col("id_nota").cast("string").alias("id_nota"),
        F.col("serie").cast("string").alias("serie"),
        F.col("cod_cliente").cast("string").alias("cod_cliente"),
        F.to_date(F.col("data_emissao")).alias("data_emissao"),
        F.col("valor_bruto").cast("double").alias("valor_bruto"),
        F.col("imposto_aliquota").cast("double").alias("imposto_aliquota"),
        F.col("vendedor").cast("string").alias("vendedor"),
        F.current_timestamp().alias("_processed_at")
    )

    # Salva na Silver como Parquet
    os.makedirs(SILVER_PROTHEUS_PATH, exist_ok=True)
    df_clean.write.mode("overwrite").parquet(SILVER_PROTHEUS_PATH)
    
    print(f"## Faturamento Protheus Silver salvo em: {SILVER_PROTHEUS_PATH}")
    spark.stop()

if __name__ == "__main__":
    run_ingestion()
