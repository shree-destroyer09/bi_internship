import os
import pandas as pd
from google.cloud import bigquery
from google.auth.exceptions import DefaultCredentialsError

class BigQueryHelper:
    def __init__(self, active_project=None, dataset_name=None):
        self.project = active_project
        self.dataset = None
        self.client = None
        self.auth_error = None
        if dataset_name:
            if ':' in dataset_name:
                self.dataset = dataset_name.split(':', 1)[1]
            else:
                self.dataset = dataset_name
        try:
            self.client = bigquery.Client(project=self.project)
        except DefaultCredentialsError as exc:
            self.auth_error = exc
            print('⚠️ BigQuery authentication failed:')
            print(exc)
            print('Set GOOGLE_APPLICATION_CREDENTIALS or run gcloud auth application-default login.')
        except Exception as exc:
            self.auth_error = exc
            print('⚠️ Unable to initialize BigQuery client:')
            print(exc)

    @property
    def is_authenticated(self):
        return self.client is not None

    def _require_client(self):
        if not self.is_authenticated:
            raise RuntimeError('BigQuery client is not initialized. Please provide valid Google Cloud credentials.')

    def list_tables(self):
        self._require_client()
        dataset_ref = f"{self.project}.{self.dataset}"
        tables = self.client.list_tables(dataset_ref)
        rows = []
        for table in tables:
            rows.append({
                'table_id': table.table_id,
                'full_table_id': table.full_table_id,
                'table_type': table.table_type,
            })
        df = pd.DataFrame(rows)
        print(df)
        return df

    def head(self, table, num_rows=3):
        self._require_client()
        table_ref = f"{self.project}.{self.dataset}.{table}"
        query = f"SELECT * FROM `{table_ref}` LIMIT {num_rows}"
        return self.query_to_pandas_safe(query)

    def query_to_pandas_safe(self, query, max_gb_scanned=None):
        self._require_client()
        job_config = bigquery.QueryJobConfig()
        if max_gb_scanned is not None:
            job_config.maximum_bytes_billed = int(max_gb_scanned * 1024**3)
        query_job = self.client.query(query, job_config=job_config)
        return query_job.result().to_dataframe()
