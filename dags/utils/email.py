# dags/utils/email.py
from airflow.models import Variable
from airflow.utils.email import send_email
from datetime import datetime
from pytz import timezone
import os
import sys

# Garante que o diretório dags está no sys.path para o Spark/Airflow achar o config
DAG_ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if DAG_ROOT not in sys.path:
    sys.path.append(DAG_ROOT)

import config.project_params as pp

def custom_failure_alert(context):
    """
    Motor de Alerta Híbrido (JONATAN ELITE):
    Envia alertas combinando Admin (Geral) + Time (Específico).
    """
    dag_id = context['dag_run'].dag_id
    task_id = context['task_instance'].task_id
    error_msg = context.get('exception') or "Erro desconhecido capturado pela DAG."

    # ---------------------------------------------------------
    # 🧠 LÓGICA DE DESTINATÁRIOS (A "ESCADINHA" JONATAN)
    # ---------------------------------------------------------
    recipients = []

    # 1. ADMINS (Recebem ABSOLUTAMENTE TUDO)
    try:
        admin_vars = Variable.get("email_admin_list")
        if admin_vars:
            recipients.extend([r.strip() for r in admin_vars.split(",")])
    except:
        print("⚠️ [EMAIL] Nenhuma lista de ADMIN encontrada via Variável.")

    # 2. TIMES ESPECÍFICOS (Recebem Alertas de Negócio/Projeto)
    try:
        project_vars = Variable.get("email_alert_list")
        if project_vars:
            recipients.extend([r.strip() for r in project_vars.split(",")])
    except:
        print("⚠️ [EMAIL] Nenhuma lista de TIME encontrada via Variável.")

    # 3. OVERRIDE DA DAG (Se passar diretamente no código da DAG)
    dag_emails = context.get('params', {}).get('email_alert_list')
    if dag_emails:
        if isinstance(dag_emails, list):
            recipients.extend(dag_emails)
        else:
            recipients.extend([r.strip() for r in dag_emails.split(",")])

    # Remove duplicados (caso o mesmo e-mail esteja em listas diferentes)
    recipients = list(set(recipients))

    # ---------------------------------------------------------

    # Horário de São Paulo
    sao_paulo_tz = timezone("America/Sao_Paulo")
    execution_date_local = datetime.now(sao_paulo_tz).strftime('%Y-%m-%d %H:%M:%S')

    subject = f"🚨 JONATAN ALERT: Falha na DAG {dag_id} | Task {task_id}"

    html_content = f"""
    <div style="font-family: Arial, sans-serif; border: 1px solid #dcdcdc; padding: 20px;">
        <h2 style="color: #d9534f; margin-top: 0;">⚠️ Alerta de Falha no Lakehouse</h2>
        <p><b>Ambiente:</b> {pp.AIRFLOW_ENV.upper()}</p>
        <p><b>DAG:</b> {dag_id}</p>
        <p><b>Task:</b> {task_id}</p>
        <p><b>Horário do Erro:</b> {execution_date_local}</p>
        <hr style="border: 0; border-top: 1px solid #eeeeee;">
        <p><b>Mensagem do Erro:</b></p>
        <pre style="background-color: #f8f8f8; padding: 10px; border: 1px solid #dddddd; white-space: pre-wrap;">{error_msg}</pre>
        <br>
        <a href="{context.get('task_instance').log_url}" 
           style="background-color: #0275d8; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">
           Ver Logs no Airflow
        </a>
    </div>
    """

    # Controle de envio: Apenas em PROD ou se a variável de dev estiver ativa
    send_in_dev = Variable.get("send_email_dev", default_var="false").lower() == "true"
    
    if pp.AIRFLOW_ENV == 'production' or send_in_dev:
        if recipients:
            print(f"## [EMAIL] Enviando Alerta para: {recipients}")
            send_email(to=recipients, subject=subject, html_content=html_content)
        else:
            print("⚠️ [EMAIL] Nenhum destinatário configurado. Alerta não enviado.")
    else:
        print(f"🕵️ [EMAIL] Modo Desenvolvimento: Alerta (não enviado) para {recipients}")
