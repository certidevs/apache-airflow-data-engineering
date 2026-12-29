"""Práctica 1 (Módulo 5): evita el TemplateNotFound en BashOperator.

Enunciado:
Cuando `bash_command` termina en `.sh`, Airflow intenta leerlo como una plantilla
Jinja y falla con `TemplateNotFound`. Corrige `crear_operador()` para que la
orden ejecute el script sin buscar ninguna plantilla (añade un espacio al final)
y añádele la variable de entorno `ENTORNO="practicas"`.

Ejecuta:
    uv run python 05-operadores/practicas/practica_1.py
"""

from airflow.providers.standard.operators.bash import BashOperator


def crear_operador() -> BashOperator:
    # TODO: evita que Airflow trate el .sh como plantilla Jinja y añade env={"ENTORNO": "practicas"}
    return BashOperator(
        task_id="ejecutar_resumen",
        bash_command="/opt/airflow/dags/resumen.sh",
    )


if __name__ == "__main__":
    op = crear_operador()
    assert op.bash_command.endswith(" "), (
        "Añade un espacio al final de bash_command cuando termine en .sh."
    )
    assert op.bash_command.strip() == "/opt/airflow/dags/resumen.sh"
    assert (op.env or {}).get("ENTORNO") == "practicas", (
        "Configura env={'ENTORNO': 'practicas'} en el BashOperator."
    )
    print("OK: BashOperator configurado sin trampa de plantillas.")
