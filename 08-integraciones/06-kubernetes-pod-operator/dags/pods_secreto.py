import pendulum
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator
from airflow.providers.cncf.kubernetes.secret import Secret
from airflow.sdk import dag

clave = Secret(
    deploy_type="env",
    deploy_target="CLAVE_BD",
    secret="secreto-brujula",
    key="clave",
)


@dag(
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    schedule=None,
    catchup=False,
    tags=["brujula"],
)
def pods_secreto():
    KubernetesPodOperator(
        task_id="usar_secreto",
        name="usar-secreto",
        image="python:3.13-slim",
        cmds=["python", "-c"],
        arguments=[
            "import os; print('longitud de la clave:', len(os.environ['CLAVE_BD']))"
        ],
        namespace="default",
        config_file="/opt/airflow/kube/config",
        in_cluster=False,
        get_logs=True,
        secrets=[clave],
    )


pods_secreto()
