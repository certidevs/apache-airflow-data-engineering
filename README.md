# apache-airflow-data-engineering

Código, datos y prácticas del curso **Orquestación con Apache Airflow** de
[CertiDevs](https://campus.certidevs.com/catalogo/cursos/certificado-completo-apache-airflow).

Aquí está el material de trabajo del curso: los DAG, ficheros de Compose,
scripts SQL, pruebas, plantillas reutilizables y prácticas extra de cada
módulo, todo ejecutándose con los datos de Brújula. **No sustituye al curso**:
las explicaciones, las capturas, los diagramas y los retos evaluables están en
el campus.

Ningún ejemplo ni prueba de este repositorio llama a servicios de pago ni
consume saldo de APIs externas.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [Docker](https://www.docker.com/)
(con Docker Compose) para los laboratorios que arrancan servicios. Desde esta
carpeta:

```bash
# Crea el entorno virtual e instala Airflow, proveedores, pytest y ruff
uv sync --group comprobacion

# Descarga y descomprime el proyecto base y los datos de Brújula en datos/
uv run python datos/descargar.py
```

Los datos no se suben al repositorio: se descargan desde el enlace público del
curso porque siempre salen iguales. En `datos/brujula-apache-airflow/` queda el
proyecto base de Compose, con PostgreSQL y Airflow.

### Seguir una lección

Las órdenes de cada lección se escriben en ese proyecto, que es el que tiene
`compose.yaml`. `preparar.py` copia allí los ficheros de la lección:

```bash
uv run python preparar.py 01-fundamentos/02-primer-dag
cd datos/brujula-apache-airflow
docker compose up -d --wait
```

La interfaz queda en `http://localhost:8080` (usuario `admin`, contraseña
`brujula`). Después, copia las órdenes de `ordenes.sh` de una en una.

Al preparar otra lección se quitan los ficheros de la anterior. Los que hayas
cambiado se guardan al lado, con el final `.tuyo`. Si la lección nueva trae
`compose.override.yaml` o la anterior lo traía, actualiza los contenedores con
`docker compose up -d --build --wait --remove-orphans`.

### Comprobar que todo funciona

Para ejecutar las pruebas de las plantillas y las comprobaciones básicas:

```bash
# Pruebas de las plantillas y de preparar.py (sin necesidad de Docker)
uv run pytest -v

# Comprobación de reglas AIR en plantillas y soluciones
uv run ruff check plantillas/ --select AIR30,AIR31
```

## Qué hay dentro

| Módulo | Lecciones | Carpeta | Extras |
| --- | :---: | --- | --- |
| 1. Fundamentos | 4 | [`01-fundamentos`](01-fundamentos/) | [`practicas/`](01-fundamentos/practicas/) |
| 2. Instalación y entorno | 5 | [`02-instalacion-entorno`](02-instalacion-entorno/) | [`chuleta.md`](02-instalacion-entorno/chuleta.md), [`practicas/`](02-instalacion-entorno/practicas/) |
| 3. DAG y planificación | 8 | [`03-dags`](03-dags/) | [`chuleta.md`](03-dags/chuleta.md), [`practicas/`](03-dags/practicas/) |
| 4. XCom y TaskFlow API | 4 | [`04-xcom-taskflow`](04-xcom-taskflow/) | [`chuleta.md`](04-xcom-taskflow/chuleta.md), [`practicas/`](04-xcom-taskflow/practicas/) |
| 5. Operadores | 5 | [`05-operadores`](05-operadores/) | [`chuleta.md`](05-operadores/chuleta.md), [`practicas/`](05-operadores/practicas/) |
| 6. Sensores y hooks | 4 | [`06-sensores-hooks`](06-sensores-hooks/) | [`chuleta.md`](06-sensores-hooks/chuleta.md), [`practicas/`](06-sensores-hooks/practicas/) |
| 7. Cargas de datos | 6 | [`07-cargas-datos`](07-cargas-datos/) | [`chuleta.md`](07-cargas-datos/chuleta.md), [`practicas/`](07-cargas-datos/practicas/) |
| 8. Integraciones | 6 | [`08-integraciones`](08-integraciones/) | [`chuleta.md`](08-integraciones/chuleta.md), [`practicas/`](08-integraciones/practicas/) |
| 9. Seguridad y producción | 9 | [`09-seguridad-produccion`](09-seguridad-produccion/) | [`chuleta.md`](09-seguridad-produccion/chuleta.md), [`practicas/`](09-seguridad-produccion/practicas/) |
| 10. CI/CD, testing y despliegue | 6 | [`10-cicd-testing`](10-cicd-testing/) | [`chuleta.md`](10-cicd-testing/chuleta.md), [`practicas/`](10-cicd-testing/practicas/) |

Cada módulo incluye su carpeta `practicas/` con ejercicios nuevos (enunciado al
principio y comprobaciones al final que fallan hasta que los resuelves) y sus
respuestas en `soluciones/`.

### Plantillas reutilizables

En [`plantillas/`](plantillas/) tienes tres piezas listas para llevar a un
proyecto propio, cada una con sus pruebas unitarias:

- [`cliente-api-airflow/`](plantillas/cliente-api-airflow/): cliente de la API
  pública con renovación de *token*, reintentos ante fallos temporales y
  registro.
- [`comprobador-dags/`](plantillas/comprobador-dags/): analizador de carpetas
  de DAG con informe en texto y JSON.
- [`esqueleto-pipeline/`](plantillas/esqueleto-pipeline/): DAG ETL idempotente
  con cálculo en `Decimal`, validación y escritura atómica.

### Módulo 1. Fundamentos

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Introducción a Apache Airflow | `01-fundamentos/01-introduccion` | `ordenes.sh` |
| Primer DAG en Apache Airflow | `01-fundamentos/02-primer-dag` | `dags/mi_primer_dag.py`, `dags/sin_llamada.py`, `ordenes.sh` |
| Concepto de DAG en Airflow | `01-fundamentos/03-dags-concepto` | `dags/recuento_diario.py`, `dags/ciclo.py`, `ordenes.sh` |
| Arquitectura de Apache Airflow | `01-fundamentos/04-arquitectura` | `ordenes.sh` |

### Módulo 2. Instalación y entorno

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Airflow en Docker Compose | `02-instalacion-entorno/01-docker-compose` | `override-jwt.yaml`, `ordenes.sh` |
| Instalación con pip o uv | `02-instalacion-entorno/02-instalacion-pip` | `ordenes.sh` |
| Configuración de Apache Airflow | `02-instalacion-entorno/03-configuracion` | `dags/cierre_caja.py`, `override-*.yaml`, `ordenes.sh` |
| Conexiones y variables | `02-instalacion-entorno/04-conexiones-variables` | `dags/*.py`, `ordenes.sh` |
| Encontrar el fallo de un DAG | `02-instalacion-entorno/05-depurar-dag` | `dags/*.py`, `ordenes.sh` |

### Módulo 3. DAG y planificación

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Definición de DAG | `03-dags/01-dag-definicion` | `dags/con_now.py`, `dags/pedidos_dia.py`, `ordenes.sh` |
| Dependencias entre tareas | `03-dags/02-dependencias` | `dags/dependencias.py`, `dags/grafos.py`, `ordenes.sh` |
| Ramas y reglas de disparo | `03-dags/03-ramas-trigger-rules` | `dags/corte.py`, `dags/ramas.py`, `dags/trampa.py`, `ordenes.sh` |
| Planificación | `03-dags/04-scheduling` | `dags/horarios.py`, `ordenes.sh` |
| Lanzar un DAG a mano con parámetros | `03-dags/05-params-ejecucion-manual` | `dags/con_ds.py`, `dags/con_hoy.py`, `dags/con_param.py`, `ordenes.sh` |
| Catchup, backfill y recargas | `03-dags/06-catchup-backfill` | `dags/ventas_noche.py`, `ordenes.sh` |
| Reintentos y tiempos máximos | `03-dags/07-reintentos-timeouts` | `dags/colgada.py`, `dags/reintentos.py`, `dags/reintentos_politica.py`, `ordenes.sh` |
| DAG dinámicos | `03-dags/08-dags-dinamicos` | `dags/*.py`, `dags/plan.yaml`, `ordenes.sh` |

### Módulo 4. XCom y TaskFlow API

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| TaskFlow API | `04-xcom-taskflow/01-taskflow-api` | `dags/*.py`, `ordenes.sh` |
| XCom en Apache Airflow | `04-xcom-taskflow/02-xcom` | `dags/*.py`, `ordenes.sh` |
| TaskFlow avanzado | `04-xcom-taskflow/03-taskflow-avanzado` | `dags/*.py`, `ordenes.sh` |
| Dynamic Task Mapping | `04-xcom-taskflow/04-dynamic-task-mapping` | `dags/*.py`, `ordenes.sh` |

### Módulo 5. Operadores

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| BashOperator | `05-operadores/01-bash-operator` | `dags/*.py`, `dags/resumen.sh`, `ordenes.sh` |
| PythonOperator y entornos aislados | `05-operadores/02-python-operator` | `dags/*.py`, `ordenes.sh` |
| Operadores SQL | `05-operadores/03-operadores-sql` | `dags/*.py`, `dags/sql/*.sql`, `ordenes.sh` |
| Providers cloud | `05-operadores/04-providers-cloud` | `Dockerfile`, `ordenes.sh` |
| Operadores propios con BaseOperator | `05-operadores/05-custom-operators` | `dags/*.py`, `plugins/*.py`, `ordenes.sh` |

### Módulo 6. Sensores y hooks

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Sensores: poke y reschedule | `06-sensores-hooks/01-sensores-introduccion` | `dags/*.py`, `ordenes.sh` |
| Sensores comunes | `06-sensores-hooks/02-sensores-comunes` | `dags/*.py`, `ordenes.sh` |
| Hooks en Apache Airflow | `06-sensores-hooks/03-hooks` | `dags/*.py`, `trabajo/*.py`, `ordenes.sh` |
| Operadores diferibles | `06-sensores-hooks/04-deferrable-operators` | `dags/*.py`, `plugins/*.py`, `trabajo/memoria.sh`, `ordenes.sh` |

### Módulo 7. Cargas de datos

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Bases de datos relacionales | `07-cargas-datos/01-bases-datos` | `dags/*.py`, `ordenes.sh` |
| Cargas idempotentes | `07-cargas-datos/02-cargas-idempotentes` | `dags/*.py`, `ordenes.sh` |
| Comprobar datos antes de publicar | `07-cargas-datos/03-calidad-publicar` | `dags/*.py`, `ordenes.sh` |
| Rehacer un periodo ya cargado | `07-cargas-datos/04-recarga-periodo` | `dags/ventas_dia.py`, `ordenes.sh` |
| Planificar por datos con assets | `07-cargas-datos/05-planificacion-assets` | `dags/*.py`, `ordenes.sh` |
| Pedir la aprobación de una persona | `07-cargas-datos/06-aprobacion-humana` | `dags/*.py`, `ordenes.sh` |

### Módulo 8. Integraciones

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Almacenamiento cloud | `08-integraciones/01-almacenamiento-cloud` | `Dockerfile`, `compose.override.yaml`, `dags/*.py`, `ordenes.sh` |
| APIs REST | `08-integraciones/02-apis-rest` | `api/servidor.py`, `compose.override.yaml`, `dags/*.py`, `ordenes.sh` |
| dbt y Cosmos | `08-integraciones/03-dbt` | `Dockerfile`, `compose.override.yaml`, `dags/*.py`, `dbt/`, `ordenes.sh` |
| Apache Spark | `08-integraciones/04-spark` | `Dockerfile`, `compose.override.yaml`, `dags/`, `scripts/`, `ordenes.sh` |
| Eventos externos (Kafka) | `08-integraciones/05-eventos-externos` | `Dockerfile`, `compose.override.yaml`, `dags/*.py`, `*.jsonl`, `ordenes.sh` |
| KubernetesPodOperator | `08-integraciones/06-kubernetes-pod-operator` | `Dockerfile`, `compose.override.yaml`, `dags/*.py`, `ordenes.sh` |

### Módulo 9. Seguridad y producción

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Tipos de executor | `09-seguridad-produccion/01-executors` | `dags/*.py`, `override.yaml`, `ordenes.sh` |
| Control de acceso RBAC | `09-seguridad-produccion/02-rbac` | `dags/*.py`, `override*.yaml`, `*.sh`, `ordenes.sh` |
| Secrets backends | `09-seguridad-produccion/03-secrets-backends` | `compose.override.yaml`, `dags/*.py`, `ordenes.sh` |
| Registros remotos | `09-seguridad-produccion/04-logging` | `compose.override.yaml`, `dags/*.py`, `listar_bucket.py`, `*.yaml`, `ordenes.sh` |
| Monitorización con Prometheus y Grafana | `09-seguridad-produccion/05-monitorizacion` | `compose.override.yaml`, `prometheus.yml`, `grafana/`, `dags/*.py`, `vigilar.py`, `ordenes.sh` |
| Plazos, alertas y callbacks | `09-seguridad-produccion/06-slas-alertas` | `compose.override.yaml`, `dags/*.py`, `plugins/avisos.py`, `ordenes.sh` |
| Ajuste y rendimiento | `09-seguridad-produccion/07-rendimiento` | `compose.override.yaml`, `dags/*.py`, `medir.sh`, `ordenes.sh` |
| La API pública | `09-seguridad-produccion/08-api-publica` | `compose.override.yaml`, `dags/carga_dia.py`, `lanzar_carga.py`, `ordenes.sh` |
| Helm en Kubernetes | `09-seguridad-produccion/09-helm-kubernetes` | `postgres.yaml`, `values.yaml`, `ordenes.sh` |

### Módulo 10. CI/CD, testing y despliegue

| Lección | Carpeta | Contenido |
| --- | --- | --- |
| Testing de DAG con pytest | `10-cicd-testing/01-testing-dags` | `dags/carga_ventas.py`, `tests/`, `pyproject.toml`, `ordenes.sh` |
| CI/CD con GitHub Actions | `10-cicd-testing/02-cicd` | `.github/workflows/ci.yml`, `dags/*.py`, `pyproject.toml`, `ordenes.sh` |
| Versiones y DAG bundles | `10-cicd-testing/03-dag-bundles-versionado` | `parte_versionado.py`, `bundle-override.yaml`, `ordenes.sh` |
| Migrar DAG heredados | `10-cicd-testing/04-migrar-2-a-3` | `comparar_timetables.py`, `dags/*.py`, `ordenes.sh` |
| Astro CLI | `10-cicd-testing/05-astro-cli` | `ordenes.sh` |
| Servicios gestionados en la nube | `10-cicd-testing/06-servicios-gestionados` | `ordenes.sh` |

## Los datos de Brújula

`datos/descargar.py` baja el archivo del curso y prepara tanto el proyecto base
(`datos/brujula-apache-airflow/`) como los ficheros CSV directos en `datos/`:

| Fichero | Qué contiene |
| --- | --- |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Productos de cada pedido, con unidades, precio y descuento |
| `productos.csv` | Catálogo de productos, categoría, precio y coste |
| `canales/` | Pedidos de marzo divididos en `app.csv`, `tienda.csv` y `web.csv` |
| `rotos/` | Ficheros con errores intencionados para probar validaciones |

## Lo que no está aquí

Las explicaciones de las lecciones, sus vídeos, capturas y diagramas, los retos
evaluables (con sus plantillas y soluciones) y el proyecto final del curso.
Todo eso está en el campus, en
[Orquestación con Apache Airflow](https://campus.certidevs.com/catalogo/cursos/certificado-completo-apache-airflow).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.
