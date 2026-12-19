# Databricks notebook source
proizvodi = spark.sql('''
                      SELECT product_id,
                      name AS naziv,
                      category AS kategorija,
                      CAST(price AS DOUBLE) AS cena

                      FROM workspace.projekat_raw.proizvodi;
                      ''')

# COMMAND ----------

proizvodi.write.mode('overwrite').saveAsTable('workspace.projekat_refined.proizvodi')