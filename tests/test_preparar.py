"""Pruebas de preparar.py con un repositorio de mentira."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import preparar


@pytest.fixture
def repo(tmp_path, monkeypatch):
    def escribe(ruta: str, texto: str) -> None:
        (tmp_path / ruta).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / ruta).write_text(texto, encoding="utf-8")

    escribe("datos/brujula-apache-airflow/compose.yaml", "base")
    escribe("datos/brujula-apache-airflow/dags/parte_diario.py", "base")
    for ruta in ("README.md", "ordenes.sh", "compose.override.yaml", "api/v1/servidor.py", "dags/api.py", "dags/__pycache__/api.pyc"):
        escribe(f"08-integraciones/02-apis-rest/{ruta}", ruta)
    for ruta in ("ordenes.sh", "dags/horarios.py"):
        escribe(f"03-dags/04-scheduling/{ruta}", ruta)
    escribe("10-cicd-testing/05-astro-cli/ordenes.sh", "astro version")
    monkeypatch.setattr(preparar, "RAIZ", tmp_path)
    monkeypatch.setattr(preparar, "PROYECTO", tmp_path / "datos/brujula-apache-airflow")
    monkeypatch.setattr(preparar, "ANOTADO", tmp_path / "datos/.leccion.json")
    return tmp_path


def hay(repo: Path) -> list[str]:
    proyecto = repo / "datos/brujula-apache-airflow"
    return sorted(p.relative_to(proyecto).as_posix() for p in proyecto.rglob("*") if p.is_file())


def test_copia_la_leccion_sin_su_portada_ni_sus_ordenes(repo):
    assert preparar.main(["08-integraciones/02-apis-rest/"]) == 0
    assert hay(repo) == ["api/v1/servidor.py", "compose.override.yaml", "compose.yaml", "dags/api.py", "dags/parte_diario.py"]


def test_al_cambiar_de_leccion_quita_la_anterior_y_no_toca_el_proyecto(repo):
    preparar.main(["08-integraciones/02-apis-rest"])
    preparar.main(["03-dags/04-scheduling"])
    assert hay(repo) == ["compose.yaml", "dags/horarios.py", "dags/parte_diario.py"]
    assert not (repo / "datos/brujula-apache-airflow/api").exists()


def test_lo_que_ha_cambiado_el_alumno_se_guarda_siempre(repo, capsys):
    dag = repo / "datos/brujula-apache-airflow/dags/horarios.py"
    for version in ("la primera", "la segunda"):
        preparar.main(["03-dags/04-scheduling"])
        dag.write_text(version, encoding="utf-8")
    preparar.main(["08-integraciones/02-apis-rest"])
    assert not dag.exists()
    assert dag.with_name("horarios.py.tuyo").read_text(encoding="utf-8") == "la primera"
    assert dag.with_name("horarios.py.tuyo-2").read_text(encoding="utf-8") == "la segunda"
    assert "dags/horarios.py.tuyo-2" in capsys.readouterr().out


def test_un_fichero_escrito_a_mano_antes_de_preparar_tampoco_se_pierde(repo):
    dag = repo / "datos/brujula-apache-airflow/dags/horarios.py"
    dag.write_text("mío", encoding="utf-8")
    preparar.main(["03-dags/04-scheduling"])
    assert dag.read_text(encoding="utf-8") == "dags/horarios.py"
    assert dag.with_name("horarios.py.tuyo").read_text(encoding="utf-8") == "mío"


def test_dice_donde_seguir_o_que_lecciones_hay(repo, capsys):
    assert preparar.main(["10-cicd-testing/05-astro-cli"]) == 0
    assert "desde datos" in capsys.readouterr().out
    assert preparar.main(["no-existe"]) == 1 and preparar.main([]) == 1
    assert "03-dags/04-scheduling" in capsys.readouterr().out
