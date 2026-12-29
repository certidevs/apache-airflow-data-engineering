"""Solución de la práctica 1 (Módulo 5)."""

from airflow.providers.standard.operators.bash import BashOperator


def crear_operador() -> BashOperator:
    return BashOperator(
        task_id="ejecutar_resumen",
        bash_command="/opt/airflow/dags/resumen.sh ",
        env={"ENTORNO": "practicas"},
    )


if __name__ == "__main__":
    op = crear_operador()
    assert op.bash_command.endswith(" ")
    assert op.bash_command.strip() == "/opt/airflow/dags/resumen.sh"
    assert (op.env or {}).get("ENTORNO") == "practicas"
    print("OK: BashOperator configurado sin trampa de plantillas.")
