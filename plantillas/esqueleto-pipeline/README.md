# Esqueleto de pipeline diario

Ejemplo base de un DAG con la lógica fuera de los decoradores, cálculo en
`Decimal`, puerta de validación y escritura atómica (con fichero temporal y
reemplazo) para que repetir la carga deje siempre el mismo resultado.

- `pipeline_diario.py`: funciones puras y definición del DAG.
- `test_pipeline.py`: pruebas unitarias sin base de datos ni *scheduler*.
