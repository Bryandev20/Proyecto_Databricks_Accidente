# Databricks notebook source

#Conectar Databricks con S3
df_raw=spark.read.format("csv")\
        .option("header","true")\
        .option("inferSchema","true")\
        .option("delimiter",";")\
        .load("s3://lakehouse-accidentes/accidentes_transito/raw/sutran/accidentes_2020_2021.csv")
display(df_raw)

# COMMAND ----------

#Guardar en Bronze (Delta Lake)
df_raw.write \
    .format("delta") \
    .mode("overwrite") \
    .save("s3://lakehouse-accidentes/accidentes_transito/bronze/accidentes")

# COMMAND ----------

#Registrar tabla en Unity Catalog
df_raw.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("unity_catalog.bronze.accidentes_raw")