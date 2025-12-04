from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from scrapper import scrape_data
from cleaner import clean_data
from loader import load_data
import logging

RAW_CSV = "/opt/airflow/data/raw.csv"
CLEAN_CSV = "/opt/airflow/data/clean.csv"
DB_PATH  = "/opt/airflow/data/output.db"

def task_scrape():
        logging.info("Starting scraping...")
        scrape_data(RAW_CSV)
        logging.info("Scraping completed.")

def task_clean():
    logging.info("Starting cleaning...")
    clean_data(RAW_CSV, CLEAN_CSV)
    logging.info("Cleaning completed.")

def task_load():
    logging.info("Starting loading into SQLite...")
    load_data(CLEAN_CSV, DB_PATH)
    logging.info("Loading completed.")
    
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='magnum_scraping_pipeline',
    default_args=default_args,
    schedule='@daily',
    start_date=datetime(2025, 12, 4),
    catchup=False,
) as dag:

    scrape_task = PythonOperator(
        task_id='scrape_data',
        python_callable=task_scrape
    )

    clean_task = PythonOperator(
        task_id='clean_data',
        python_callable=task_clean
    )

    load_task = PythonOperator(
        task_id='load_data',
        python_callable=task_load
    )

    # Последовательность: scrape → clean → load
    scrape_task >> clean_task >> load_task