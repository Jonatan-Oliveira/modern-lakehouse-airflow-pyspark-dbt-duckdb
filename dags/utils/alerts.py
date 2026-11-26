from airflow.utils.email import send_email

def custom_failure_alert(context, email_list):
    """
    Função simples para enviar alerta de falha.
    """
    dag_id = context.get('task_instance').dag_id
    task_id = context.get('task_instance').task_id
    error = context.get('exception')
    
    subject = f"Airflow Alert: Task Failed - {dag_id}.{task_id}"
    body = f"A tarefa {task_id} na DAG {dag_id} falhou.<br>Erro: {error}"
    
    # send_email(to=email_list, subject=subject, html_content=body)
    print(f"ALERTA DE FALHA EM {dag_id}.{task_id}: {error}")
