from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cliente import ClienteApiAirflow, ConfigApiAirflow, ErrorApiAirflow


class RespuestaFalsa:
    def __init__(self, status_code: int, payload: dict | None = None, text: str | None = None) -> None:
        self.status_code = status_code
        self._payload = payload or {}
        self.text = text if text is not None else json.dumps(self._payload)

    def json(self) -> dict:
        return self._payload


class SesionFalsa:
    def __init__(self, tokens: list[RespuestaFalsa], respuestas: list[RespuestaFalsa]) -> None:
        self.tokens = list(tokens)
        self.respuestas = list(respuestas)
        self.llamadas: list[tuple[str, str, dict]] = []

    def post(self, url: str, json: dict | None = None, timeout: float = 10.0) -> RespuestaFalsa:
        self.llamadas.append(("POST", url, {"json": json}))
        return self.tokens.pop(0)

    def request(self, metodo: str, url: str, **kwargs) -> RespuestaFalsa:
        self.llamadas.append((metodo, url, kwargs))
        return self.respuestas.pop(0)


def _config() -> ConfigApiAirflow:
    return ConfigApiAirflow(
        base_url="http://airflow.local:8080",
        usuario="admin",
        clave="demo",
        max_reintentos=3,
        espera_base=0.1,
    )


def test_listar_dags_pide_token_una_vez():
    sesion = SesionFalsa(
        tokens=[RespuestaFalsa(200, {"access_token": "tok-1"})],
        respuestas=[
            RespuestaFalsa(200, {"dags": [{"dag_id": "parte_diario"}]}),
            RespuestaFalsa(200, {"dag_bundles": [{"name": "dags-folder"}]}),
        ],
    )
    cliente = ClienteApiAirflow(_config(), sesion=sesion, dormir=lambda _: None)
    assert cliente.listar_dags() == [{"dag_id": "parte_diario"}]
    assert cliente.listar_bundles() == [{"name": "dags-folder"}]
    llamadas_token = [c for c in sesion.llamadas if c[1].endswith("/auth/token")]
    assert len(llamadas_token) == 1


def test_reintenta_ante_503_con_backoff():
    esperas: list[float] = []
    sesion = SesionFalsa(
        tokens=[RespuestaFalsa(200, {"access_token": "tok-1"})],
        respuestas=[
            RespuestaFalsa(503, text="ocupado"),
            RespuestaFalsa(502, text="pasarela"),
            RespuestaFalsa(200, {"dag_run_id": "manual__1", "state": "queued"}),
        ],
    )
    cliente = ClienteApiAirflow(_config(), sesion=sesion, dormir=esperas.append)
    res = cliente.lanzar_dag("carga_ventas", conf={"dia": "2025-03-10"})
    assert res["dag_run_id"] == "manual__1"
    assert esperas == [0.1, 0.2]


def test_renueva_token_tras_401():
    sesion = SesionFalsa(
        tokens=[
            RespuestaFalsa(200, {"access_token": "viejo"}),
            RespuestaFalsa(200, {"access_token": "nuevo"}),
        ],
        respuestas=[
            RespuestaFalsa(401, text="caducado"),
            RespuestaFalsa(200, {"state": "success"}),
        ],
    )
    cliente = ClienteApiAirflow(_config(), sesion=sesion, dormir=lambda _: None)
    assert cliente.estado_ejecucion("carga_ventas", "manual__1") == "success"
    autorizaciones = [
        c[2]["headers"]["Authorization"]
        for c in sesion.llamadas
        if not c[1].endswith("/auth/token")
    ]
    assert autorizaciones == ["Bearer viejo", "Bearer nuevo"]


def test_fallo_404_no_reintenta():
    esperas: list[float] = []
    sesion = SesionFalsa(
        tokens=[RespuestaFalsa(200, {"access_token": "tok-1"})],
        respuestas=[RespuestaFalsa(404, text="no existe")],
    )
    cliente = ClienteApiAirflow(_config(), sesion=sesion, dormir=esperas.append)
    with pytest.raises(ErrorApiAirflow) as exc:
        cliente.estado_ejecucion("inexistente", "manual__1")
    assert exc.value.status_code == 404
    assert esperas == []
