# spark_jobs/data_quality_report.py
from pyspark.sql import SparkSession
import pyspark.sql.functions as F
import sys
import os

# Adiciona o diretório de DAGs ao path para pegar as configs
sys.path.append("/opt/airflow/dags")
from config.project_params import DATA_DIR
from config.data_quality_config import DATA_QUALITY_CHECKS
from datetime import datetime, timedelta

def run_report():
    spark = SparkSession.builder.appName("Moderno Elite Auditor").getOrCreate()
    
    report_lines = []
    report_lines.append("# 🎖️ RELATÓRIO DE GOVERNANÇA E QUALIDADE - PADRÃO ELITE")
    report_lines.append(f"**DATA DE AUDITORIA:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("\n" + "="*70)

    for obj, config in DATA_QUALITY_CHECKS.items():
        obj_path = f"{DATA_DIR}/silver/{obj}"
        if not os.path.exists(obj_path):
            report_lines.append(f"⚠️ TABELA: {obj.upper()} -> [NÃO ENCONTRADA NA SILVER]")
            continue

        try:
            df = spark.read.parquet(obj_path)
            total_rows = df.count()
            
            pk_list = config.get("pk", [])
            dup_count = 0
            if pk_list:
                dup_count = df.groupBy(pk_list).count().filter("count > 1").count()

            not_null_cols = config.get("not_null", [])
            null_dict = {}
            for col in not_null_cols:
                if col in df.columns:
                    null_count = df.filter(F.col(col).isNull() | (F.col(col) == "")).count()
                    if null_count > 0: null_dict[col] = null_count

            fresh_col = config.get("freshness_col")
            fresh_status = "✅ OK"
            if fresh_col in df.columns:
                max_date = df.select(F.max(fresh_col)).collect()[0][0]
                if max_date:
                    delta = datetime.now() - max_date
                    limit = timedelta(hours=config.get("max_delay_hours", 24))
                    if delta > limit:
                        fresh_status = f"❌ ATRASADO (Última carga: {max_date.strftime('%Y-%m-%d %H:%M')})"

            status = "🟢 SAUDÁVEL" if dup_count == 0 and not null_dict and "❌" not in fresh_status else "🔴 ALERTA!"
            
            report_lines.append(f"\n### TABELA: {obj.upper()} | STATUS: {status}")
            report_lines.append(f"- **Total de Linhas:** {total_rows}")
            report_lines.append(f"- **Duplicatas Detectadas (PK):** {dup_count}")
            if null_dict:
                report_lines.append(f"- **Falhas de Preenchimento (Null):** `{null_dict}`")
            report_lines.append(f"- **Frescor de Dados:** {fresh_status}")
            report_lines.append("-" * 30)
            
        except Exception as e:
            report_lines.append(f"⚠️ ERRO AO AUDITAR {obj}: {str(e)}")

    # Imprime no log (Airflow)
    full_report = "\n".join(report_lines)
    print(full_report)

    # Persiste em arquivo Markdown (usando a pasta /dags pois ela já está mapeada)
    report_path = "/opt/airflow/dags/ULTIMO_RELATORIO_QUALIDADE.md"
    try:
        os.makedirs(os.path.dirname(report_path), exist_ok=True)
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(full_report)
        print(f"✅ Relatório persistido com sucesso em: {report_path}")
    except Exception as e:
        print(f"⚠️ Erro ao persistir arquivo de relatório em {report_path}: {str(e)}")

    spark.stop()

if __name__ == "__main__":
    run_report()
