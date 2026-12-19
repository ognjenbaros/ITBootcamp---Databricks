# Databricks notebook source
prodaja = spark.sql('''
                    SELECT order_id AS racun_id,
                    date_format(created_at, 'HH:mm:ss') AS vreme,
                    date_format(created_at, 'yyyy-MM-dd') AS datum,
                    customer_id,
                    store AS prodavnica,
                    product_id,
                    CAST(qty AS INTEGER) AS kolicina,
                    CAST(unit_price AS DOUBLE) AS cena,
                    ROUND(kolicina * cena, 2) AS iznos
                    
                    FROM workspace.projekat_raw.prodaja;
                    ''').distinct()

# COMMAND ----------

prodaja.write.mode('overwrite').saveAsTable('workspace.projekat_refined.prodaja')

# COMMAND ----------

