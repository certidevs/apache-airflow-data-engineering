import pendulum
from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator
from airflow.sdk import dag
from kubernetes.client import models as k8s


@dag(
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    schedule=None,
    catchup=False,
    tags=["brujula"],
)
def pods_memoria():
    KubernetesPodOperator(
        task_id="reservar",
        name="reservar-memoria",
        image="python:3.13-slim",
        cmds=["python", "-c"],
        arguments=["x = bytearray(200 * 1024 * 1024); print('reservados 200 MiB')"],
        namespace="default",
        config_file="/opt/airflow/kube/config",
        in_cluster=False,
        get_logs=True,
        container_resources=k8s.V1ResourceRequirements(
            requests={"memory": "32Mi", "cpu": "100m"},
            limits={"memory": "64Mi", "cpu": "200m"},
        ),
        on_finish_action="keep_pod",
    )


pods_memoria()
