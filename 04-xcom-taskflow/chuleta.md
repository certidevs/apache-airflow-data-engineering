# Chuleta: XCom, TaskFlow y Dynamic Task Mapping

## Patrones de TaskFlow API

| Patrón | Uso |
| --- | --- |
| `@task` | Convierte una función de Python en una tarea |
| `@task(multiple_outputs=True)` | Desempaqueta las claves de un diccionario como salidas XCom independientes |
| `@task_group(group_id=...)` | Agrupa tareas en la interfaz y añade prefijo a sus identificadores |
| `@setup` / `@teardown` | Prepara un recurso antes y lo libera al final aunque fallen las tareas intermedias |
| `get_current_context()` | Lee `logical_date`, `params`, `dag_run` y metadatos desde dentro de la tarea |

## Límites y buenas prácticas de XCom

| Pregunta | Regla práctica |
| --- | --- |
| ¿Qué debe ir en XCom? | Contadores, rutas a ficheros, identificadores y resúmenes pequeños |
| ¿Qué no debe ir en XCom? | DataFrames grandes, JSON de megabytes ni objetos no serializables |
| ¿Qué pasa al pasar un objeto propio? | Falla al serializar si no es tipo básico JSON (`dict`, `list`, `str`, `int`, `float`, `bool`, `None`) |

## Dynamic Task Mapping

| Método | Qué hace |
| --- | --- |
| `.partial(arg_fijo=...).expand(x=lista)` | Lanza una copia de la tarea por cada elemento de `lista`, fijando `arg_fijo` |
| `.expand_kwargs(lista_de_dicts)` | Lanza una copia con distintos pares de argumentos por elemento |
| `reduce` / tarea siguiente | Recibe una lista con los resultados de todas las copias mapeadas |
