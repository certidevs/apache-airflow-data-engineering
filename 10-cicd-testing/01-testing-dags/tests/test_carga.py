from pathlib import Path

import pytest
from airflow.dag_processing.dagbag import DagBag

DAGS = Path(__file__).resolve().parent.parent / "dags"


@pytest.fixture(scope="module")
def bag():
    return DagBag(dag_folder=str(DAGS))


def test_dags_se_importan(bag):
    assert bag.import_errors == {}
    assert "carga_ventas" in bag.dags


def test_revisar_va_antes_de_publicar(bag):
    dag = bag.dags["carga_ventas"]
    revisar = dag.get_task("revisar_ventas")
    assert "publicar_ventas" in revisar.downstream_task_ids
