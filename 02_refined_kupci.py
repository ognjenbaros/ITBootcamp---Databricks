# Databricks notebook source
def clean_phone(phone:str):
    phone = phone.replace(' ', '').replace('/','').replace('-','')

    if phone.startswith('000'):
        return None
    
    if phone.startswith('0'):
        phone = phone[1:]
        phone = '+381' + phone

    if len(phone) > 13 or len(phone) < 12:
        return None
    else:
        return phone


# COMMAND ----------

spark.udf.register('clean_phone', clean_phone, 'string')

# COMMAND ----------

kupci = spark.sql('''
                  SELECT customer_id,
                  name AS ime,
                  email,
                  clean_phone(phone) AS telefon,
                  city AS grad

                  FROM workspace.projekat_raw.kupci;
                  ''')

# COMMAND ----------

kupci.write.mode('overwrite').saveAsTable('workspace.projekat_refined.kupci')

# COMMAND ----------

