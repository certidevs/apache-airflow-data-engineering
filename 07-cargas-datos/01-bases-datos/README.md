# Airflow con bases de datos relacionales

Lee los pedidos y las líneas del 10 de marzo, calcula el importe con Decimal y guarda 9 filas en ventas con PostgresHook. Compara insertar fila a fila, por lotes y con COPY, y ve qué queda a medias sin una transacción.

- `dags/cargar_a_medias.py`
- `dags/cargar_dia.py`
- `dags/cargar_todos.py`
- `ordenes.sh`: las órdenes de la lección, en orden

Para seguirla, desde la carpeta del repositorio:

```bash
uv run python preparar.py 07-cargas-datos/01-bases-datos
```
