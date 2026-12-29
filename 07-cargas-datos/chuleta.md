# Chuleta: cargas idempotentes, calidad y `Asset`

## Patrones para cargar datos una sola vez

| Patrón | Cómo funciona | Cuándo elegirlo |
| --- | --- | --- |
| `DELETE` + `INSERT` en una transacción | Borra el rango de fechas y vuelve a insertarlo antes del `COMMIT` | Recargas por día o mes |
| `INSERT ... ON CONFLICT DO UPDATE` | Actualiza si la clave ya existe o inserta si es nueva | Cargas incrementales con clave única |
| Tabla de paso + comprobación + intercambio | Valida los datos en `staging` antes de tocar la tabla pública | Cuando no puedes publicar datos rotos |

## Planificación por datos con `Asset`

| Pieza | Función |
| --- | --- |
| `Asset("...")` | Identifica el conjunto de datos que produce un DAG y consume otro |
| `outlets=[asset]` | Marca en una tarea que al terminar actualiza ese `Asset` |
| `schedule=[asset]` | Lanza el DAG consumidor cuando el `Asset` recibe una actualización |
