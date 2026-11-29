ANÁLISIS DE PLANTAS DE ENERGÍA DEL MUNDO

DASHBOARD PUBLICADO

[Ver Dashboard](https://dashboard-power-plant-qtozgs5m6rokqtfrm2qtxg.streamlit.app/)

DESCRIPCIÓN DEL PROYECTO

Este proyecto presenta un análisis exploratorio de datos sobre la infraestructura de generación eléctrica a nivel mundial utilizando el conjunto de datos Global Power Plant Database.

El análisis permite identificar cómo se distribuyen las plantas de energía según la fuente utilizada para generar electricidad, así como las diferencias en capacidad instalada entre las distintas tecnologías energéticas.

Para ello se desarrolló un dashboard interactivo en Streamlit que facilita la exploración de los datos mediante filtros y visualizaciones dinámicas.

El objetivo principal es comunicar hallazgos relevantes de manera clara y accesible, apoyando la comprensión de las características de las plantas eléctricas registradas en diferentes países del mundo.

CAPTURA DEL DASHBOARD

captura_dashboard.png

HALLAZGOS PRINCIPALES DEL ANÁLISIS

Las plantas presentan diferencias importantes en su capacidad instalada según la fuente de energía utilizada.
Algunos tipos de combustible concentran una mayor cantidad de plantas dentro del conjunto de datos.
Se observan valores extremos de capacidad que reflejan la existencia de centrales eléctricas de gran escala.
La distribución de la capacidad instalada no es uniforme entre los diferentes tipos de energía.
Los filtros permiten analizar de forma interactiva distintos escenarios energéticos.

INSTRUCCIONES DE INSTALACIÓN Y EJECUCIÓN LOCAL

PASO 1: CLONAR EL REPOSITORIO

git clone https://github.com/claudiaavilabar/dashboard-power-plant.git

PASO 2: INGRESAR A LA CARPETA DEL PROYECTO

cd dashboard-power-plant

PASO 3: INSTALAR LAS DEPENDENCIAS

pip install -r requirements.txt

PASO 4: EJECUTAR LA APLICACIÓN

streamlit run app.py

PASO 5: ABRIR EL NAVEGADOR

http://localhost:8501

ESTRUCTURA DEL REPOSITORIO
app.py
global_power_plant_database.csv
requirements.txt
README.md
captura_dashboard.png

LIBRERÍAS UTILIZADAS
streamlit
pandas
matplotlib
seaborn

INFORMACIÓN DEL ESTUDIANTE

NOMBRE: Claudia Patricia Avila Barbosa

CURSO: Programación para el Análisis de Datos

UNIVERSIDAD: Universidad Nacional Abierta y a Distancia (UNAD)

FECHA: Diciembre 2026
