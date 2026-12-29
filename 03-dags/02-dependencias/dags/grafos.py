from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.sdk import DAG, chain, cross_downstream

with DAG("en_cadena", schedule=None, tags=["brujula", "dependencias"]):
    extraer = EmptyOperator(task_id="extraer")
    limpiar = [EmptyOperator(task_id=f"limpiar_{canal}") for canal in ("web", "app")]
    cargar = [EmptyOperator(task_id=f"cargar_{canal}") for canal in ("web", "app")]
    avisar = EmptyOperator(task_id="avisar")
    chain(extraer, limpiar, cargar, avisar)

with DAG("cruzado", schedule=None, tags=["brujula", "dependencias"]):
    web = EmptyOperator(task_id="cargar_web")
    app = EmptyOperator(task_id="cargar_app")
    informe = EmptyOperator(task_id="informe")
    panel = EmptyOperator(task_id="panel")
    cross_downstream([web, app], [informe, panel])
