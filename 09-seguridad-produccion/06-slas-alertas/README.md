# SLAs, alertas y callbacks en Apache Airflow

Usar DeadlineAlert, el sustituto de los SLA, para avisar de que una ejecución va tarde. Encontrar el error de un aviso que falla sin que la interfaz lo diga. Elegir entre avisar por ejecución o por tarea con on_failure_callback y mandar el correo con SmtpNotifier.

- `compose.override.yaml`
- `dags/parte_con_plazo.py`
- `dags/parte_falla.py`
- `dags/parte_tres_canales.py`
- `plugins/avisos.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 09-seguridad-produccion/06-slas-alertas
```
