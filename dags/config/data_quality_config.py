# dags/config/data_quality_config.py

# Dicionário de Checks de Qualidade (Inspirado no Padrão Profissional)
# Aqui definimos as "Regras de Ouro" para cada tabela
DATA_QUALITY_CHECKS = {
    "vendas_silver": {
        "pk": ["id_venda"],
        "not_null": ["id_venda", "data_venda", "valor_total"],
        "freshness_col": "_processed_at",
        "max_delay_hours": 24
    },
    "metas_silver": {
        "pk": ["ano_mes", "cliente"], # Colunas técnicas na Silver
        "not_null": ["ano_mes", "cliente", " denominador_igi "],
        "freshness_col": "_processed_at",
        "max_delay_hours": 72
    },
    "clientes_silver": {
        "pk": ["id_cliente"],
        "not_null": ["id_cliente", "nome_cliente"],
        "freshness_col": "_processed_at",
        "max_delay_hours": 168 # Atualização semanal
    }
}
