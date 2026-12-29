from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comprobador import evaluar_carpeta


def test_dag_valido_sin_errores(tmp_path: Path):
    dag_file = tmp_path / "dag_sano.py"
    dag_file.write_text(
        """
import pendulum
from airflow.sdk import dag, task

@dag(
    dag_id="dag_sano",
    schedule=None,
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    tags=["brujula"],
    default_args={"retries": 2},
)
def dag_sano():
    @task
    def paso():
        return 1
    paso()

dag_sano()
""",
        encoding="utf-8",
    )
    informe = evaluar_carpeta(tmp_path)
    assert informe.correcto is True
    assert informe.total_dags == 1
    assert informe.hallazgos == []
    datos = json.loads(informe.a_json())
    assert datos["dags_revisados"] == ["dag_sano"]


def test_detecta_error_de_importacion(tmp_path: Path):
    (tmp_path / "dag_roto.py").write_text(
        "from airflow.sdk import dag\nfrom modulo_que_no_existe import Nada\n",
        encoding="utf-8",
    )
    informe = evaluar_carpeta(tmp_path)
    assert informe.correcto is False
    assert any(h.nivel == "error" and "dag_roto.py" in h.origen for h in informe.hallazgos)
    assert "CON ERRORES" in informe.a_texto()


def test_avisa_sin_tags_y_sin_reintentos(tmp_path: Path):
    (tmp_path / "dag_minimo.py").write_text(
        """
from airflow.sdk import dag, task

@dag(dag_id="DagConMayus", schedule=None)
def d():
    @task
    def tarea():
        return 1
    tarea()

d()
""",
        encoding="utf-8",
    )
    informe = evaluar_carpeta(tmp_path, exigir_tags=True, min_retries=1)
    assert informe.correcto is True
    mensajes = " | ".join(h.mensaje for h in informe.hallazgos)
    assert "snake_case" in mensajes
    assert "tags" in mensajes
    assert "reintentos" in mensajes
