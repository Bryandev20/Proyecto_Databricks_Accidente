# Databricks notebook source
#Leer desde Bronze
df_bronze = spark.read.format("delta") \
    .load("s3://lakehouse-accidentes/accidentes_transito/bronze/accidentes")


# COMMAND ----------


from pyspark.sql.functions import col, expr, to_date

df_silver = df_bronze.select(
    to_date(col("FECHA"), "yyyyMMdd").alias("fecha"),
    col("HORA").alias("hora"),
    col("DEPARTAMENTO").alias("departamento"),
    col("CODIGO_V�A").alias("codigo_via"),
    col("MODALIDAD").alias("modalidad"),
    expr("try_cast(FALLECIDOS as int)").alias("fallecidos"),
    expr("try_cast(HERIDOS as int)").alias("heridos")
)

# COMMAND ----------

#Eliminar registros inválidos
df_silver = df_silver.filter(
    (col("departamento").isNotNull()) &
    (col("fecha").isNotNull())
)

# COMMAND ----------

#Guardar en la capa silver
df_silver.write\
    .format("delta")\
    .mode("overwrite")\
    .save("s3://lakehouse-accidentes/accidentes_transito/silver/accidentes")

# COMMAND ----------

#registrar como tabla
df_silver.write.format("delta") \
    .mode("overwrite") \
    .saveAsTable("unity_catalog.silver.accidentes_silver")