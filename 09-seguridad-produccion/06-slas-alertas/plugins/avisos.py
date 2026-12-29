from pathlib import Path

AVISOS = Path("/opt/airflow/trabajo/avisos.txt")


def aviso_plazo(context):
    with AVISOS.open("a", encoding="utf-8") as fichero:
        fichero.write(f"Plazo vencido: {context['dag_run']['dag_id']}\n")
