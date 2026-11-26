-- macros/generate_schema_name.sql
-- Essa macro garante que o dbt use o nome exato do schema que pedirmos (silver, gold)
-- sem colocar o 'main_' na frente, igual no Moderno Lakehouse e BigQuery.

{% macro generate_schema_name(custom_schema_name, node) -%}
    {%- if custom_schema_name is none -%}
        {{ target.schema }}
    {%- else -%}
        {{ custom_schema_name | trim }}
    {%- endif -%}
{%- endmacro %}
