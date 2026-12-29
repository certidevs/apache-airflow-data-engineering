from airflow.sdk import dag, task


@dag(schedule=None, tags=["brujula"])
def parte_en_un_pod():
    @task(executor="KubernetesExecutor")
    def publicar():
        print("Parte publicado")

    publicar()


parte_en_un_pod()
