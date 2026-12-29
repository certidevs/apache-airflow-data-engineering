"""Dos aprobaciones con 30 segundos de plazo: sin y con defaults."""
from datetime import timedelta

from airflow.providers.standard.operators.hitl import ApprovalOperator
from airflow.sdk import dag


@dag(schedule=None, tags=["brujula"])
def publicar_timeout():
    ApprovalOperator(task_id="sin_defaults", subject="¿Publicar?",
                     response_timeout=timedelta(seconds=30))
    ApprovalOperator(task_id="con_defaults", subject="¿Publicar?",
                     response_timeout=timedelta(seconds=30), defaults="Reject")


publicar_timeout()
