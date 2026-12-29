# Comprobar los datos antes de publicar

Cargas un 10 de marzo con fallos y el DAG sale en verde. Con SQLColumnCheckOperator y SQLTableCheckOperator entre la tabla de paso y ventas, el dato malo no se publica, y también se detiene un día sin pedidos.

- `dags/cargar_con_revision.py`
- `dags/cargar_sin_revisar.py`
- `dags/ventas_de_paso.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 07-cargas-datos/03-calidad-publicar
```
