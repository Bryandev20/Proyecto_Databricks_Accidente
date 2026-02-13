# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE unity_catalog.gold.fact_accidentes AS
# MAGIC SELECT
# MAGIC fecha,
# MAGIC hora,
# MAGIC departamento,
# MAGIC codigo_via,
# MAGIC modalidad,
# MAGIC fallecidos,
# MAGIC heridos
# MAGIC from unity_catalog.silver.accidentes_silver;

# COMMAND ----------

# MAGIC %sql
# MAGIC select
# MAGIC * 
# MAGIC from unity_catalog.gold.fact_accidentes

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE unity_catalog.gold.accidentes_departamentos AS
# MAGIC SELECT 
# MAGIC     DEPARTAMENTO,
# MAGIC     COUNT(*) AS total_accidentes,
# MAGIC     SUM(FALLECIDOS) AS total_fallecidos,
# MAGIC     SUM(HERIDOS) AS total_heridos
# MAGIC FROM unity_catalog.silver.accidentes_silver
# MAGIC GROUP BY DEPARTAMENTO;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM unity_catalog.gold.accidentes_departamentos
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC --Ranking de departamentos
# MAGIC CREATE OR REPLACE TABLE unity_catalog.gold.rank_departamento AS
# MAGIC SELECT 
# MAGIC departamento,
# MAGIC COUNT(*) as total_accidentes,
# MAGIC RANK() OVER (order by COUNT(*) DESC) AS ranking
# MAGIC FROM unity_catalog.silver.accidentes_silver
# MAGIC GROUP BY departamento;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * 
# MAGIC FROM unity_catalog.gold.rank_departamento
# MAGIC LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM unity_catalog.silver.accidentes_silver

# COMMAND ----------

# MAGIC %sql
# MAGIC --Modalidad de accidente más frecuente
# MAGIC CREATE OR REPLACE TABLE unity_catalog.gold.modalidad_accidente AS 
# MAGIC SELECT
# MAGIC modalidad,
# MAGIC COUNT(*) AS Conteo_Modalidad
# MAGIC FROM unity_catalog.silver.accidentes_silver
# MAGIC GROUP BY modalidad
# MAGIC ORDER BY Conteo_Modalidad DESC;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select *
# MAGIC from unity_catalog.gold.modalidad_accidente
# MAGIC limit 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC --modalidad es más peligrosa
# MAGIC CREATE OR REPLACE TABLE unity_catalog.gold.modalidad_letal AS 
# MAGIC SELECT 
# MAGIC modalidad,
# MAGIC COUNT(*) AS Conteo_Modalidad,
# MAGIC SUM(fallecidos) as Total_fallecidos,
# MAGIC ROUND(SUM(fallecidos)/COUNT(*),4) AS tasa_letalidad
# MAGIC FROM unity_catalog.silver.accidentes_silver
# MAGIC GROUP BY modalidad
# MAGIC ORDER BY tasa_letalidad DESC;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC select *
# MAGIC from unity_catalog.gold.modalidad_letal
# MAGIC limit 10;