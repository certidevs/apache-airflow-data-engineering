import pendulum
from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import dag, task

SCRIPT = "/opt/airflow/dags/resumen.sh "


@dag(
    dag_id="parte_bash",
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula", "bash"],
)
def parte_bash():
    contar = BashOperator(
        task_id="contar_pedidos",
        bash_command=SCRIPT,
        env={"DIA": "{{ ds }}"},
    )

    @task.bash(env={"DIA": "{{ ds }}"})
    def contar_de_nuevo() -> str:
        return 'grep -c "^[^,]*,[^,]*,${DIA} " /opt/airflow/datos/pedidos.csv'

    @task
    def anunciar(total: str, repeticion: str):
        print(f"Primera cuenta: {total}. Segunda cuenta: {repeticion}.")

    anunciar(contar.output, contar_de_nuevo())


parte_bash()
