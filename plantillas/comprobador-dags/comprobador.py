"""Comprobador de calidad para una carpeta de DAG de Apache Airflow."""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable

from airflow.dag_processing.dagbag import DagBag

PATRON_ID = re.compile(r"^[a-z][a-z0-9_]*$")


@dataclass
class Hallazgo:
    nivel: str  # "error" o "aviso"
    origen: str
    mensaje: str


@dataclass
class InformeDags:
    carpeta: str
    total_dags: int
    dags_revisados: list[str] = field(default_factory=list)
    hallazgos: list[Hallazgo] = field(default_factory=list)

    @property
    def correcto(self) -> bool:
        return not any(h.nivel == "error" for h in self.hallazgos)

    def a_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, indent=2)

    def a_texto(self) -> str:
        lineas = [
            f"Carpeta: {self.carpeta}",
            f"DAG cargados: {self.total_dags}",
            f"Estado: {'OK' if self.correcto else 'CON ERRORES'}",
        ]
        if not self.hallazgos:
            lineas.append("Sin hallazgos.")
        else:
            for h in self.hallazgos:
                lineas.append(f"[{h.nivel.upper()}] {h.origen}: {h.mensaje}")
        return "\n".join(lineas)


def evaluar_carpeta(
    carpeta: Path | str,
    exigir_tags: bool = True,
    min_retries: int = 1,
    dags_excluidos: Iterable[str] = (),
) -> InformeDags:
    """Carga los DAG de `carpeta` con DagBag y aplica comprobaciones básicas."""
    ruta = Path(carpeta).resolve()
    bag = DagBag(dag_folder=str(ruta), safe_mode=False)
    excluidos = set(dags_excluidos)
    informe = InformeDags(carpeta=str(ruta), total_dags=len(bag.dags))

    for fichero, error in sorted(bag.import_errors.items()):
        primera = error.strip().splitlines()[-1] if error.strip() else "error al importar"
        informe.hallazgos.append(Hallazgo("error", Path(fichero).name, f"Error de importación: {primera}"))

    for dag_id, dag in sorted(bag.dags.items()):
        if dag_id in excluidos:
            continue
        informe.dags_revisados.append(dag_id)

        if not PATRON_ID.match(dag_id):
            informe.hallazgos.append(
                Hallazgo("aviso", dag_id, "El dag_id debería ir en snake_case minúsculas.")
            )
        if not dag.tasks:
            informe.hallazgos.append(Hallazgo("error", dag_id, "El DAG no contiene ninguna tarea."))
        if exigir_tags and not dag.tags:
            informe.hallazgos.append(Hallazgo("aviso", dag_id, "El DAG no tiene etiquetas (tags)."))

        sin_reintentos = [
            t.task_id for t in dag.tasks if (t.retries or 0) < min_retries
        ]
        if sin_reintentos and min_retries > 0:
            informe.hallazgos.append(
                Hallazgo(
                    "aviso",
                    dag_id,
                    f"Tareas con menos de {min_retries} reintentos: {', '.join(sorted(sin_reintentos))}",
                )
            )

        if dag.start_date is None and dag.schedule is not None:
            informe.hallazgos.append(
                Hallazgo("error", dag_id, "Un DAG con planificación necesita una start_date fija.")
            )

    return informe


if __name__ == "__main__":
    import sys

    destino = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dags")
    resultado = evaluar_carpeta(destino)
    print(resultado.a_texto())
    sys.exit(0 if resultado.correcto else 1)
