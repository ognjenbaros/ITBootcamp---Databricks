# Databricks notebook source
# MAGIC %sql
# MAGIC
# MAGIC ALTER TABLE workspace.projekat_refined.kupci CLUSTER BY (customer_id, grad);
# MAGIC OPTIMIZE workspace.projekat_refined.kupci;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC ALTER TABLE workspace.projekat_refined.proizvodi CLUSTER BY (kategorija, product_id);
# MAGIC OPTIMIZE workspace.projekat_refined.proizvodi;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC ALTER TABLE workspace.projekat_refined.prodaja CLUSTER BY (datum, prodavnica);
# MAGIC OPTIMIZE workspace.projekat_refined.prodaja;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC ALTER TABLE workspace.projekat_modeled.model CLUSTER BY (kog_dana, u_kojoj_prodavnici, cega);
# MAGIC OPTIMIZE workspace.projekat_modeled.model;