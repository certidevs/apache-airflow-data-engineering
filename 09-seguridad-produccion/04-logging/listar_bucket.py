from airflow.providers.amazon.aws.hooks.s3 import S3Hook

for clave in S3Hook("logs_s3").list_keys("airflow-logs"):
    print(clave)
