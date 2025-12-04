# SIS Mini Data Pipeline – magnum.kz
## Team Members
| Name               | ID          |
|-------------------|------------|
| Amirgali Sanzhar   | 22B030621  |
| Duman Bayron       | 22B030147  |
---
## Project Description

This project implements a mini data pipeline (SIS Mini Data Pipeline) for automatically collecting, cleaning, and loading product data from [Magnum.kz](https://magnum.kz/) into a local SQLite database.  

The pipeline consists of three main stages:

1. **Scraping** – collecting product data from the Magnum website, including dynamically loaded content and infinite scrolling.  
2. **Cleaning** – preprocessing the data by removing duplicates, validating product names, prices, and categories.  
3. **Loading** – saving the cleaned data into a SQLite database for further analysis.  

---

## Project Structure
```text
magnum_sis/
│
├── config/                     # Configuration files
│   └── airflow.cfg             # Airflow configuration
│
├── dags/                       # Airflow DAG files
│   ├── __pycache__/            # Python cache
│   ├── cleaner.py              # Data cleaning module
│   ├── loader.py               # Data loading module
│   ├── magnum_scraper/         # Main scraper package
│   └── scraper.py              # Main scraping script
│
├── data/                       # Project data
│   ├── raw.csv                 # Raw scraped data
│   ├── clean.csv               # Cleaned data
│   └── output.db               # SQLite database
│
├── env/                        # Environment files and virtual environments
│
├── logs/                       # Execution logs
│   ├── dag_id=magnum_sc.../    # Specific DAG logs
│   └── dag_processor/          # DAG processor logs
│
├── plugins/                    # Airflow plugins
│   └── env/                    # Plugin environment
│
├── docker-compose.yaml          # Docker Compose configuration
├── Dockerfile                  # Docker image definition
├── README.md                   # Project documentation
└── requirements.txt            # Python dependencies
```
## Prerequisites

Before running the pipeline, make sure you have:

- Python 3.11
- Docker & Docker Compose
- Chrome or Chromium browser and ChromeDriver (required for Selenium scraping)
- Internet connection (for scraping Magnum.kz)

## How to Run Airflow
Use Docker
1. Build and start the containers:

```bash
docker compose build
docker compose up -d
```

2.Open the Airflow UI in your browser: ```http://localhost:8080```
- Username:airflow
- Password:airflow

3.Inside the Airflow UI:

- Find the DAG named `magnum_scraping_pipeline`  
- Enable the DAG by switching it on  
- Trigger a manual run or wait for the scheduled execution
<img width="1914" height="864" alt="image" src="https://github.com/user-attachments/assets/c288e7ae-db91-4ff1-8730-f2140fc13629" />

Once the DAG completes successfully:
- Each task will display a green **"success"** status  
- Task logs will be available for inspection  
- The SQLite database `data/output.db` will be updated with the latest data
<img width="1914" height="867" alt="image" src="https://github.com/user-attachments/assets/36d8bac0-fcef-4d39-ae10-173587515675" />

## Data Samples

Raw CSV:
<img width="1567" height="891" alt="image" src="https://github.com/user-attachments/assets/1bee5b75-063d-4d59-9c47-20b2d38f673f" />

Cleaned CSV
<img width="1686" height="891" alt="image" src="https://github.com/user-attachments/assets/731114ae-2da5-4200-b522-0760eac8a906" />
