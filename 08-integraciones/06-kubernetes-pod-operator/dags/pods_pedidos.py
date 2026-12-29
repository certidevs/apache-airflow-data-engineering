import pendulum
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator
from airflow.sdk import dag, task
from kubernetes.client import models as k8s


@dag(
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    schedule=None,
    catchup=False,
    tags=["brujula"],
)
def pods_pedidos():
    contar = KubernetesPodOperator(
        task_id="contar",
        name="contar-pedidos",
        image="python:3.13-slim",
        cmds=["python", "-c"],
        arguments=[
            """
import csv
import json

with open("/datos/pedidos.csv", encoding="utf-8") as f:
    filas = sum(1 for _ in csv.DictReader(f))

print("hola desde el pod")
with open("/airflow/xcom/return.json", "w", encoding="utf-8") as f:
    json.dump({"filas": filas}, f)
"""
        ],
        namespace="default",
        config_file="/opt/airflow/kube/config",
        in_cluster=False,
        get_logs=True,
        do_xcom_push=True,
        volumes=[
            k8s.V1Volume(
                name="pedidos",
                config_map=k8s.V1ConfigMapVolumeSource(name="brujula-pedidos"),
            )
        ],
        volume_mounts=[
            k8s.V1VolumeMount(
                name="pedidos", mount_path="/datos", read_only=True
            )
        ],
        on_finish_action="delete_pod",
    )

    @task
    def leer(valor):
        print("valor recibido:", valor)

    leer(contar.output)


pods_pedidos()
