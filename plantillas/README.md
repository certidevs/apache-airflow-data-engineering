# Plantillas reutilizables

Piezas listas para llevarte a tus propios proyectos de Apache Airflow, cada una
con sus pruebas automatizadas (sin necesidad de arrancar Docker ni usar claves
reales).

- [`cliente-api-airflow/`](cliente-api-airflow/): cliente de la API pública de
  Airflow con renovación automática de *token*, reintentos ante fallos
  temporales y registro estructurado.
- [`comprobador-dags/`](comprobador-dags/): analizador que revisa una carpeta de
  DAG (errores de carga, ciclos, `start_date` fija, `retries`, etiquetas) y
  genera un informe en texto y JSON.
- [`esqueleto-pipeline/`](esqueleto-pipeline/): estructura base de un DAG ETL
  idempotente con cálculo exacto en `Decimal`, puerta de calidad y separación
  entre lógica y orquestación.

Ejecuta todas sus pruebas desde la raíz del repositorio:

```bash
uv run pytest -v
```
