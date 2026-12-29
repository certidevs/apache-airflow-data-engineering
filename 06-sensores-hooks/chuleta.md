# Chuleta: sensores, hooks y operadores diferibles

## Comparación de modos de espera

| Modo | Ocupa *worker* mientras espera | Dónde duerme | Cuándo usarlo |
| --- | --- | --- | --- |
| `poke` | Sí | En el propio proceso | Esperas muy cortas (pocos segundos) |
| `reschedule` | No | Vuelve a cola entre comprobaciones | Esperas de minutos sin *triggerer* |
| `deferrable=True` | No | En el `triggerer` (asíncrono) | Muchas esperas simultáneas o largas |

## Parámetros clave de un sensor

| Parámetro | Qué controla |
| --- | --- |
| `poke_interval` | Segundos entre comprobaciones |
| `timeout` | Segundos máximos antes de dar la espera por agotada |
| `soft_fail` | Si `True`, pasa a `skipped` al agotar `timeout` en lugar de `failed` |
| `mode` | `"poke"` o `"reschedule"` |

## Hooks frente a operadores

| Pieza | Para qué sirve |
| --- | --- |
| Hook | Encapsula la conexión y ofrece métodos (`get_conn`, `get_first`, `run`) |
| Operador | Define una tarea completa del grafo (suele apoyarse en un hook) |
| Trigger | Corrutina asíncrona que ejecuta el `triggerer` en una tarea *deferrable* |
