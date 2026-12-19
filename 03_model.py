# Databricks notebook source
model = spark.sql('''
                  SELECT p.kolicina AS koliko,
                  pr.naziv AS cega,
                  k.ime AS kome,
                  p.prodavnica AS u_kojoj_prodavnici,
                  p.datum AS kog_dana
                  FROM workspace.projekat_refined.prodaja AS p
                  JOIN workspace.projekat_refined.kupci AS k ON k.customer_id = p.customer_id
                  JOIN workspace.projekat_refined.proizvodi AS pr ON pr.product_id = p.product_id
                  ''')

# COMMAND ----------

model.write.mode('overwrite').saveAsTable('workspace.projekat_modeled.model')

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT * FROM workspace.projekat_modeled.model;

# COMMAND ----------

