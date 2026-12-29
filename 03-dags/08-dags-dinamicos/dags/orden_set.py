from pathlib import Path

import yaml
from airflow.sdk import chain, dag, task

with Path("/opt/airflow/dags/plan.yaml").open(encoding="utf-8") as f:
    PLAN = yaml.safe_load(f)["ficheros"]


@dag(schedule=None, tags=["brujula", "orden"])
def orden_set():
    @task
    def revisar(nombre: str):
        print(nombre)

    tareas = [
        revisar.override(task_id=f"revisar_{Path(n).stem}")(n) for n in set(PLAN)
    ]
    chain(*tareas)


orden_set()
