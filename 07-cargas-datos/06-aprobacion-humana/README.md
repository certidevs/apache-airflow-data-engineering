# Pedir la aprobación de una persona

Si las ventas de un día cambian más de un 50 % respecto al anterior, el DAG para y pregunta antes de publicar. ApprovalOperator espera en awaiting_input sin ocupar sitio y la respuesta decide si la tarea siguiente se ejecuta o se salta.

- `dags/publicar_con_aprobacion.py`
- `dags/publicar_timeout.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 07-cargas-datos/06-aprobacion-humana
```
