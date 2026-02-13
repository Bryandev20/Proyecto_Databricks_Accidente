# 🚦 Análisis de Accidentes de Tránsito en Carreteras del Perú (2020–2021)  
### 📊 Data Engineering & Business Intelligence Project

---

## 🧠 Descripción del Proyecto

Este proyecto tiene como objetivo analizar los accidentes de tránsito ocurridos en carreteras nacionales y departamentales del Perú durante los años 2020 y 2021.

La información fue obtenida del portal de datos abiertos del Estado Peruano, donde se publica de forma oficial el dataset de accidentes de tránsito:

🔗 **Fuente de datos oficial:**  
https://www.datosabiertos.gob.pe/dataset/accidentes-de-tr%C3%A1nsito-en-carreteras

Cada registro incluye las siguientes variables:


- Fecha  
- Hora  
- Departamento  
- Código de vía  
- Kilómetro  
- Modalidad del accidente  
- Número de fallecidos  
- Número de heridos  

El proyecto implementa una arquitectura moderna de ingeniería de datos basada en la Medallion Architecture dentro de Databricks, utilizando almacenamiento en la nube y posterior visualización en Power BI.

---

## ☁️ Almacenamiento en la Nube

El dataset en formato CSV fue cargado en un bucket de Amazon S3, lo que permitió:

- Centralizar el almacenamiento
- Escalar el procesamiento
- Integrar fácilmente con Databricks
- Garantizar seguridad y control de acceso

---

## 🏗️ Arquitectura Medallion (Databricks)

Se implementó un enfoque de arquitectura por capas para asegurar calidad, trazabilidad y optimización de los datos.

### 🥉 Bronze Layer – Datos Crudos
- Ingesta directa desde S3
- Datos sin transformación
- Conservación del dataset original

### 🥈 Silver Layer – Datos Limpios
- Limpieza de valores nulos
- Corrección de tipos de datos
- Eliminación de inconsistencias
- Estandarización de columnas

### 🥇 Gold Layer – Datos Agregados
- Creación de métricas consolidadas
- Tablas optimizadas para análisis
- Cálculo de indicadores clave (KPIs)

Este enfoque permitió aplicar buenas prácticas de ingeniería de datos bajo un modelo tipo Lakehouse.

---

## 📊 Visualización en Power BI

Las tablas generadas en la capa Gold fueron conectadas a Power BI mediante el conector nativo de Databricks (modo Importación).

Se desarrolló un dashboard interactivo que permite analizar:

- Evolución mensual de accidentes (2020 vs 2021)
- Accidentes por departamento
- Modalidades más frecuentes
- Distribución de fallecidos y heridos
- Indicadores generales de siniestralidad

---

## 💡 Resultados

Gracias a la integración de almacenamiento en la nube, procesamiento en Databricks y visualización en Power BI, se logró:

✔ Implementar una arquitectura escalable tipo Lakehouse  
✔ Aplicar modelo Medallion para mejorar la calidad de los datos  
✔ Optimizar el dataset para análisis empresarial  
✔ Diseñar un dashboard interactivo para apoyo en la toma de decisiones  

---

## 🧰 Tecnologías Utilizadas

- Amazon S3 – Almacenamiento en la nube  
- Databricks – Procesamiento distribuido  
- Delta Lake – Gestión de datos transaccionales  
- PySpark – Transformación y limpieza de datos  
- Power BI – Visualización y análisis interactivo  

---

## 🧑‍💻 Autor

**Bryan Edwin Toma Rojas**  
Estudiante de Ingeniería de Sistemas  
Lima, Perú  
📧 bryantoma.dev@gmail.com
