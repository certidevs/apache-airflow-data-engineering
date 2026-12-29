from airflow.providers.smtp.notifications.smtp import SmtpNotifier
from airflow.sdk import dag, task

correo = SmtpNotifier(
    smtp_conn_id="smtp",
    from_email="airflow@brujula.example",
    to="equipo@brujula.example",
    subject="Ha fallado {{ dag.dag_id }}",
    html_content="<p>Revisa la ejecución {{ run_id }}.</p>",
)


@dag(schedule=None, tags=["brujula"], on_failure_callback=correo)
def parte_falla():
    @task
    def contar():
        raise ValueError("No hay pedidos del día")

    contar()


parte_falla()
