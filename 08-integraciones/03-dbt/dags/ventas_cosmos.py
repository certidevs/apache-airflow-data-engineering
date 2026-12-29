import pendulum
from airflow.sdk import dag
from cosmos import DbtTaskGroup, ExecutionConfig, ProfileConfig, ProjectConfig, RenderConfig
from cosmos.constants import InvocationMode, LoadMode

from carga_ventas import cargar_ventas

DBT = "/opt/airflow/dbt-venv/bin/dbt"
PROYECTO = "/opt/airflow/dbt"


@dag(
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
)
def ventas_cosmos():
    modelos = DbtTaskGroup(
        group_id="modelos_dbt",
        project_config=ProjectConfig(PROYECTO),
        profile_config=ProfileConfig(
            profile_name="brujula",
            target_name="dev",
            profiles_yml_filepath=f"{PROYECTO}/profiles.yml",
        ),
        execution_config=ExecutionConfig(
            dbt_executable_path=DBT,
            invocation_mode=InvocationMode.SUBPROCESS,
        ),
        render_config=RenderConfig(
            load_method=LoadMode.DBT_LS,
            dbt_executable_path=DBT,
            invocation_mode=InvocationMode.SUBPROCESS,
        ),
    )
    cargar_ventas() >> modelos


ventas_cosmos()
