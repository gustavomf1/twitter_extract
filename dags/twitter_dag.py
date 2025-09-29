from airflow import DAG
from datetime import timedelta
from airflow.utils.dates import days_ago
from operators.twitter_operator import TwitterOperator
from os.path import join

with DAG(
    dag_id="TwitterDag",
    start_date=days_ago(2),
    schedule_interval="@daily",
    catchup=False
) as dag:

    query = "data science"

    twitter_task = TwitterOperator(
        task_id="twitter_task",
        file_path=join(
            "/opt/airflow/data/twitter_datascience",
            "extract_date={{ ds }}",
            "datascience_{{ ds_nodash }}.json"
        ),
        query=query,
        start_time="{{ data_interval_start.strftime('%Y-%m-%dT%H:%M:%S.00Z') }}",
        end_time="{{ data_interval_end.strftime('%Y-%m-%dT%H:%M:%S.00Z') }}"
    )