# Databricks notebook source
from pyspark.sql import functions as F

PRODAJA = "workspace.projekat_refined.prodaja"
PROIZVODI = "workspace.projekat_refined.proizvodi"

# COMMAND ----------

# MAGIC %md
# MAGIC ## A. Koliki je prihod svake prodavnice? 

# COMMAND ----------

prodavnice = spark.table(PRODAJA)

prodavnice_uk_iznos = prodavnice.groupBy('prodavnica').agg(F.round(F.sum('iznos'), 2).alias('uk_iznos')).orderBy('uk_iznos', ascending = False)

display(prodavnice_uk_iznos)

# COMMAND ----------

# MAGIC %md
# MAGIC ## B. Koliko računa je veće od 10.000 dinara?

# COMMAND ----------

stavke = spark.table(PRODAJA).groupBy('racun_id').agg(F.sum('iznos').alias('ukupan_iznos'))

broj_stavki = stavke.filter(F.col('ukupan_iznos') >  10000).count()

print(f'Računa preko 10.000 dinara ima {broj_stavki}.')

# COMMAND ----------

# MAGIC %md
# MAGIC ## C. Koliki je prihod svake kategorije i koliki je njen udeo u ukupnom prihodu?

# COMMAND ----------

proizvodi = spark.table(PROIZVODI).select(F.col('product_id'), F.col('kategorija'))

prodaja = spark.table(PRODAJA).select(F.col('product_id'), F.col('iznos'))

df = prodaja.join(proizvodi, on = 'product_id', how = 'left')

ukupno = df.select(F.sum('iznos')).first()[0]

df.groupBy(F.col('kategorija')).agg(F.round(F.sum('iznos'), 2).alias('iznos_po_kategoriji')).withColumn('udeo', F.round(100 *  F.col('iznos_po_kategoriji') / ukupno, 2)).orderBy('udeo', ascending = False).fillna('nepoznato').show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## D. Koji proizvod je svakog dana prodat u najviše komada?

# COMMAND ----------

proizvodi = spark.table(PROIZVODI).select(F.col('product_id'), F.col('naziv'))

prodaja = spark.table(PRODAJA).select(F.col('datum'), F.col('product_id'), F.col('kolicina'))

df = prodaja.join(proizvodi, on = 'product_id', how = 'left')


po_danu_po_proizvodu = df.groupBy('datum', 'naziv').agg(F.sum('kolicina').alias('uk_prodato'))

max_po_danu = po_danu_po_proizvodu.groupBy('datum').agg(F.max('uk_prodato').alias('max_prodato'))

po_danu_po_proizvodu.join(max_po_danu, on = 'datum', how = 'inner').filter(F.col('uk_prodato') == F.col('max_prodato')).select('datum', 'naziv', 'uk_prodato').orderBy('datum').show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## E. Koliki je prosečan račun kupaca sa karticom, a koliki bez kartice? Gde je prosečan račun najveći?

# COMMAND ----------

racuni = (
    spark.table(PRODAJA)
    .withColumn('tip', F.when(F.col('customer_id').isNull(), 'bez kartice').otherwise('sa karticom'))
    .groupBy('racun_id', 'prodavnica', 'tip')
    .agg(F.round(F.sum('iznos'), 2).alias('ukupno'))
)
racuni.cache()
prosecno_sa_karticom = racuni.filter(F.col('tip') == 'sa karticom').select(F.round(F.avg('ukupno'), 2)).first()[0]
prosecno_bez_kartice = racuni.filter(F.col('tip') == 'bez kartice').select(F.round(F.avg('ukupno'), 2)).first()[0]

print(f'Prosečan račun sa karticom iznosi {prosecno_sa_karticom} din, dok prosečan račun bez kartice iznosi {prosecno_bez_kartice} din.')

najveci_prosecan = racuni.groupBy('prodavnica', 'tip').agg(F.round(F.avg('ukupno'), 2).alias('prosek')).orderBy(F.col('prosek').desc()).first()

print('Najveći prosečan račun je u ', end = '')
for i in range(len(najveci_prosecan)):
    print(najveci_prosecan[i], end = ' ')
racuni.unpersist()

# COMMAND ----------

