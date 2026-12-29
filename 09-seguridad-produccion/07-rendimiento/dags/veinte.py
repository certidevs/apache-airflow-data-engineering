import time

from airflow.sdk import dag, task


def crear(dag_id, pool="default_pool", **limites):
    @dag(dag_id=dag_id, schedule=None, tags=["brujula"], **limites)
    def veinte():
        @task(pool=pool)
        def dormir():
            time.sleep(10)

        for i in range(20):
            peso = 10 if i >= 17 else 1
            dormir.override(task_id=f"tarea_{i:02d}", priority_weight=peso)()

    veinte()


crear("veinte_tareas")
crear("veinte_de_cuatro_en_cuatro", max_active_tasks=4)
crear("veinte_en_fila", max_active_runs=1)
crear("veinte_con_pool", pool="ventas")
