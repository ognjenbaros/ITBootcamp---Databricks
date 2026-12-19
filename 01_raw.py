# Databricks notebook source
path = '/Volumes/workspace/projekat_raw/fajlovi/'

# COMMAND ----------

spark.sql('''CREATE OR REPLACE TABLE workspace.projekat_raw.prodaja AS
SELECT
  *,
  _metadata.file_name AS izvorni_fajl
FROM read_files(
  '/Volumes/workspace/projekat_raw/fajlovi/prodaja/',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);''')


# COMMAND ----------

kupci = spark.sql('''CREATE OR REPLACE TABLE workspace.projekat_raw.kupci AS
SELECT
  *,
  _metadata.file_name AS izvorni_fajl
FROM read_files(
  '/Volumes/workspace/projekat_raw/fajlovi/kupci/',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);''')

# COMMAND ----------

proizvodi = spark.sql('''CREATE OR REPLACE TABLE workspace.projekat_raw.proizvodi AS
SELECT
  *,
  _metadata.file_name AS izvorni_fajl
FROM read_files(
  '/Volumes/workspace/projekat_raw/fajlovi/proizvodi/',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);''')