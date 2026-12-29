from datetime import timedelta

from airflow.sdk import ExceptionRetryPolicy, RetryAction, RetryRule, dag, task

POLITICA = ExceptionRetryPolicy(
    rules=[
        RetryRule(
            exception=ConnectionError,
            action=RetryAction.RETRY,
            retry_delay=timedelta(seconds=10),
        ),
        RetryRule(exception=ValueError, action=RetryAction.FAIL),
    ]
)


@dag(schedule=None, tags=["brujula", "reintentos"])
def reintentos_politica():
    @task(retries=3, retry_policy=POLITICA)
    def dato_malo():
        raise ValueError("el fichero no trae la columna canal")

    @task(retries=3, retry_policy=POLITICA)
    def red_caida():
        raise ConnectionError("la red se ha cortado")

    dato_malo()
    red_caida()


reintentos_politica()
