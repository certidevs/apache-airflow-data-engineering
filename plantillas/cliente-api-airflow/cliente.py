"""Cliente sencillo para la API pública de Airflow con renovación de token y reintentos."""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass
from typing import Any, Callable

import requests

logger = logging.getLogger("cliente_api_airflow")

ESTADOS_REINTENTABLES = {429, 500, 502, 503, 504}


class ErrorApiAirflow(RuntimeError):
    """Error al comunicarse con la API pública de Airflow."""

    def __init__(self, mensaje: str, status_code: int | None = None) -> None:
        super().__init__(mensaje)
        self.status_code = status_code


@dataclass
class ConfigApiAirflow:
    base_url: str
    usuario: str
    clave: str
    timeout: float = 10.0
    max_reintentos: int = 3
    espera_base: float = 0.5


class ClienteApiAirflow:
    """Envuelve las llamadas a /auth/token y /api/v2 con reintentos y registro.

    Puedes pasar una `sesion` compatible con `requests.Session` (útil en
    pruebas) y una función `dormir` para evitar esperas reales en los tests.
    """

    def __init__(
        self,
        config: ConfigApiAirflow,
        sesion: Any | None = None,
        dormir: Callable[[float], None] = time.sleep,
    ) -> None:
        self.config = config
        self.base_url = config.base_url.rstrip("/")
        self.sesion = sesion if sesion is not None else requests.Session()
        self.dormir = dormir
        self._token: str | None = None

    def _pedir_token(self) -> str:
        url = f"{self.base_url}/auth/token"
        logger.info("Solicitando token en %s", url)
        respuesta = self.sesion.post(
            url,
            json={"username": self.config.usuario, "password": self.config.clave},
            timeout=self.config.timeout,
        )
        if respuesta.status_code >= 400:
            raise ErrorApiAirflow(
                f"No se pudo obtener token ({respuesta.status_code}): {respuesta.text}",
                status_code=respuesta.status_code,
            )
        datos = respuesta.json()
        token = datos.get("access_token")
        if not token:
            raise ErrorApiAirflow("La respuesta de /auth/token no incluye access_token")
        self._token = token
        return token

    def _cabeceras(self) -> dict[str, str]:
        token = self._token or self._pedir_token()
        return {"Authorization": f"Bearer {token}", "Accept": "application/json"}

    def pedir(self, metodo: str, ruta: str, **kwargs: Any) -> dict[str, Any]:
        url = f"{self.base_url}/{ruta.lstrip('/')}"
        renovo_token = False
        intento = 0
        while True:
            intento += 1
            cabeceras = self._cabeceras()
            cabeceras.update(kwargs.pop("headers", {}))
            logger.debug("Petición %s %s (intento %d)", metodo, url, intento)
            try:
                respuesta = self.sesion.request(
                    metodo,
                    url,
                    headers=cabeceras,
                    timeout=self.config.timeout,
                    **kwargs,
                )
            except requests.RequestException as exc:
                if intento >= self.config.max_reintentos:
                    raise ErrorApiAirflow(f"Fallo de red tras {intento} intentos: {exc}") from exc
                espera = self.config.espera_base * (2 ** (intento - 1))
                logger.warning("Fallo de red (%s). Reintentando en %.2fs", exc, espera)
                self.dormir(espera)
                continue

            if respuesta.status_code == 401 and not renovo_token:
                logger.info("Token caducado (401). Renovando y repitiendo la petición.")
                self._token = None
                renovo_token = True
                intento -= 1
                continue

            if respuesta.status_code in ESTADOS_REINTENTABLES and intento < self.config.max_reintentos:
                espera = self.config.espera_base * (2 ** (intento - 1))
                logger.warning(
                    "Respuesta %d en %s. Reintentando en %.2fs (intento %d/%d).",
                    respuesta.status_code,
                    ruta,
                    espera,
                    intento,
                    self.config.max_reintentos,
                )
                self.dormir(espera)
                continue

            if respuesta.status_code >= 400:
                raise ErrorApiAirflow(
                    f"Error {respuesta.status_code} en {metodo} {ruta}: {respuesta.text}",
                    status_code=respuesta.status_code,
                )
            return respuesta.json() if respuesta.text else {}

    def listar_dags(self, solo_activos: bool = False) -> list[dict[str, Any]]:
        params = {"paused": "false"} if solo_activos else {}
        return self.pedir("GET", "/api/v2/dags", params=params).get("dags", [])

    def listar_bundles(self) -> list[dict[str, Any]]:
        return self.pedir("GET", "/api/v2/dagBundles").get("dag_bundles", [])

    def lanzar_dag(self, dag_id: str, conf: dict[str, Any] | None = None, logical_date: str | None = None) -> dict[str, Any]:
        cuerpo: dict[str, Any] = {"conf": conf or {}}
        if logical_date is not None:
            cuerpo["logical_date"] = logical_date
        return self.pedir("POST", f"/api/v2/dags/{dag_id}/dagRuns", json=cuerpo)

    def estado_ejecucion(self, dag_id: str, dag_run_id: str) -> str:
        datos = self.pedir("GET", f"/api/v2/dags/{dag_id}/dagRuns/{dag_run_id}")
        return str(datos.get("state", "unknown"))
