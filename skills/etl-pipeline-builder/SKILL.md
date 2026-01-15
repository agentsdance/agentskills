---
name: etl-pipeline-builder
description: Build ETL (Extract, Transform, Load) pipelines. Use when the user needs to process data between systems, create data workflows, or automate data transformations.
---

# ETL Pipeline Builder

Create data pipelines for extracting, transforming, and loading data.

## Node.js Pipeline

```javascript
import { pipeline } from 'stream/promises';
import { createReadStream, createWriteStream } from 'fs';
import { Transform } from 'stream';

// Extract: Read from source
const extract = createReadStream('source.json');

// Transform: Process data
const transform = new Transform({
  objectMode: true,
  transform(chunk, encoding, callback) {
    try {
      const data = JSON.parse(chunk);
      const transformed = {
        id: data.id,
        name: data.name.toUpperCase(),
        processed_at: new Date().toISOString()
      };
      callback(null, JSON.stringify(transformed) + '\n');
    } catch (error) {
      callback(error);
    }
  }
});

// Load: Write to destination
const load = createWriteStream('output.json');

// Run pipeline
await pipeline(extract, transform, load);
```

## Python ETL

```python
import pandas as pd
from sqlalchemy import create_engine

class ETLPipeline:
    def __init__(self, source_config, dest_config):
        self.source_engine = create_engine(source_config)
        self.dest_engine = create_engine(dest_config)

    def extract(self, query):
        """Extract data from source."""
        return pd.read_sql(query, self.source_engine)

    def transform(self, df):
        """Transform the data."""
        # Clean data
        df = df.dropna(subset=['email'])
        df['email'] = df['email'].str.lower()

        # Add computed columns
        df['full_name'] = df['first_name'] + ' ' + df['last_name']

        # Aggregate
        df = df.groupby('region').agg({
            'amount': 'sum',
            'order_id': 'count'
        }).reset_index()

        return df

    def load(self, df, table_name):
        """Load data to destination."""
        df.to_sql(
            table_name,
            self.dest_engine,
            if_exists='replace',
            index=False
        )

    def run(self, query, table_name):
        """Execute the full pipeline."""
        print("Extracting...")
        df = self.extract(query)
        print(f"Extracted {len(df)} rows")

        print("Transforming...")
        df = self.transform(df)
        print(f"Transformed to {len(df)} rows")

        print("Loading...")
        self.load(df, table_name)
        print("Complete!")
```

## Airflow DAG

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

default_args = {
    'owner': 'data-team',
    'retries': 3,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'daily_etl',
    default_args=default_args,
    schedule_interval='0 6 * * *',
    start_date=datetime(2024, 1, 1),
) as dag:

    extract_task = PythonOperator(
        task_id='extract',
        python_callable=extract_data
    )

    transform_task = PythonOperator(
        task_id='transform',
        python_callable=transform_data
    )

    load_task = PythonOperator(
        task_id='load',
        python_callable=load_data
    )

    extract_task >> transform_task >> load_task
```
