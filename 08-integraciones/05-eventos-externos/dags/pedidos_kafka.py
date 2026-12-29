import json
from decimal import Decimal

import pendulum
from airflow.providers.common.messaging.triggers.msg_queue import MessageQueueTrigger
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import Asset, AssetWatcher, dag, task

pedidos = Asset(
    "pedidos_kafka",
    watchers=[
        AssetWatcher(
            name="pedidos_kafka",
            trigger=MessageQueueTrigger(scheme="kafka", topics=["pedidos"]),
        ),
    ],
)


@dag(
    schedule=[pedidos],
    start_date=pendulum.datetime(2025, 3, 1, tz="Europe/Madrid"),
    catchup=False,
    tags=["brujula"],
)
def pedidos_kafka():
    @task
    def guardar(triggering_asset_events):
        hook = PostgresHook(postgres_conn_id="brujula")
        hook.run(
            "CREATE TABLE IF NOT EXISTS ventas (pedido_id integer PRIMARY KEY, dia date, "
            "canal text, estado text, importe numeric(10,2))"
        )
        for evento in triggering_asset_events[pedidos]:
            print("Mensaje recibido:", evento.extra["payload"])
            pedido = json.loads(evento.extra["payload"], parse_float=Decimal)
            hook.run(
                "INSERT INTO ventas VALUES (%s, %s, %s, %s, %s) "
                "ON CONFLICT (pedido_id) DO NOTHING",
                parameters=(
                    pedido["pedido_id"],
                    pedido["dia"],
                    pedido["canal"],
                    pedido["estado"],
                    pedido["importe"],
                ),
            )

    guardar()


pedidos_kafka()
