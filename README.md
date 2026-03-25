# Scalable ELT Data Pipeline

An end-to-end data engineering pipeline designed to process, transform, and validate automotive inventory data. This project demonstrates a modern ELT (Extract, Load, Transform) workflow using Python, DuckDB, and dbt, automated with GitHub Actions. 

## Architecture & Tech Stack

* **Data Ingestion:** Python
* **Data Warehouse:** DuckDB
* **Data Transformation:** dbt
* **CI/CD & Automation:** GitHub Actions

## Core Pipeline Components

### 1. Data Ingestion
A custom Python script (`ingest.py`) handles the extraction and loading of raw CSV data into a local DuckDB database. To ensure data consistency and reliability, the ingestion layer features:
* **Upsert Logic:** Prevents duplicate records by utilizing a unique identifier, dynamically removing duplicates during the ingestion phase.
* **Schema Evolution:** Automatically handles structural changes and accommodates differences across incoming data batches.

### 2. Data Transformation (dbt)
Data modeling and transformation are executed via dbt (using the `dbt-duckdb` adapter), materializing the raw data into analytical views. 
The transformation layer consists of:
* **`vehicles/all_cars`**: A staging model that selects and standardizes all data from the source table.
* **`vehicles/brand_model_stats`**: An aggregation model calculating the minimum, median, and maximum values for manufacturing year, mileage, and price across each brand-model combination.
* **`vehicles/high_value_cars`**: An analytical model utilizing window functions to identify the top 10 percentiles of cars based on price, partitioned by manufacturing year.

### 3. Data Quality & Validations
Rigorous data testing was implemented using standard dbt tests and the `dbt_utils` package to enforce data integrity and ensure logical consistency:
* **Range Acceptance:** Validates that vehicle prices are non-negative and manufacturing years fall within a logical timeframe (1886-2027).
* **Composite Keys:** Ensures that the combination of `brand` and `model` is strictly unique in the aggregated statistics view.
* **Mathematical Logic:** Asserts that the calculated `min_price` is always less than or equal to the `max_price`.

## CI/CD Automation & Data Lineage

### Continuous Integration (GitHub Actions)
To ensure code reliability and continuous integration, an automated CI workflow (`.github/workflows/dbt-ci.yml`) is configured. On every repository push, the workflow automatically:
* Provisions an isolated runner and sets up the Python environment.
* Installs required packages dynamically from `requirements.txt`.
* Executes the Python ingestion script to build the DuckDB database.
* Runs `dbt run` to build the models and `dbt test` to guarantee data integrity.

### Data Documentation & Lineage
To make the data models accessible for downstream consumers, the project is comprehensively documented at both the model and column levels. 

> **Documentation Showcase:**
> Below are snapshots of the generated dbt documentation, showcasing column-level descriptions and the data lineage pipeline:
> 
> **Data Lineage:** Visualizing the flow from the raw DuckDB source to the final views.
> ![Lineage](.github/images/dbt_lineage_graph.png)
> 
> **Staging Model (all_cars):** Full column descriptions ensuring data clarity.
> ![All Cars](.github/images/all_cars_docs.png)
> 
> **Aggregation Model (brand_model_stats):** > ![Stats](.github/images/brand_model_stats_docs.png)
> 
> **Window Function Model (high_value_cars):** > ![High Value](.github/images/high_value_cars.png)

## Local Setup & Execution

### 1. Environment Setup
Create and activate a virtual environment:
1. Create a virtual environment: `python -m venv venv`
2. Activate the environment.
3. Install requirements: `pip install -r requirements.txt`

## 2.Run Data Ingestion
* To load the CSV files into the local DuckDB database, run `python ingest.py`.

## 3. Run dbt Transformations & Tests
To check the dbt connection and build the models:
cd transform
dbt deps
dbt run
dbt test

## 4. View Documentation locally
dbt docs generate
dbt docs serve