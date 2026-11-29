# Análisis de Plantas de Energía del Mundo

https://dashboard-power-plant-qtozgs5m6rokqtfrm2qtxg.streamlit.app/

## Descripción del proyecto
Este proyecto desarrolla un análisis exploratorio de datos sobre la infraestructura de generación eléctrica a nivel mundial utilizando el conjunto de datos Global Power Plant Database, que contiene información de más de 29.000 plantas de energía distribuidas en diferentes países.

El propósito del análisis es identificar las fuentes de energía más utilizadas, comparar sus capacidades de generación y explorar los patrones existentes en la distribución de las plantas eléctricas alrededor del mundo. Para ello, se emplearon técnicas de análisis de datos y visualización que permiten comprender de manera clara las diferencias entre los distintos tipos de combustible utilizados para la producción de electricidad.

Con base en los resultados obtenidos, se construyó un dashboard interactivo en Streamlit que facilita la exploración dinámica de la información mediante filtros, métricas y gráficos. Esta herramienta permite analizar el comportamiento de las plantas de generación según su capacidad instalada y la fuente de energía utilizada, proporcionando una visión general de la estructura energética mundial.

## Dashboard publicado
🔗 *Acceder al dashboard:* https://dashboard-power-plant-qtozgs5m6rokqtfrm2qtxg.streamlit.app/
![Captura del dashboard](captura_dashboard.png)

## Hallazgos principales del análisis
- Se identificaron diferencias significativas en la capacidad instalada de las plantas según la fuente de energía utilizada, lo que evidencia comportamientos distintos entre las tecnologías de generación eléctrica.
- Las fuentes de energía renovable, especialmente la hidroeléctrica, la solar y la eólica, concentran una gran proporción de las plantas registradas en la base de datos, reflejando su amplia adopción a nivel mundial.
- Aunque algunas fuentes como el carbón y la energía nuclear cuentan con un menor número de instalaciones, presentan capacidades de generación considerablemente más altas, lo que indica una mayor producción energética por planta.
- La distribución de la capacidad instalada no es uniforme, ya que se observan valores extremos asociados a centrales de gran escala que influyen significativamente en el comportamiento general de los datos.
- El uso de filtros interactivos permite explorar y comparar de manera dinámica las características de las plantas eléctricas según el tipo de combustible y su capacidad de generación, facilitando la identificación de patrones y tendencias relevantes.

## Instrucciones de instalación y ejecución local

### Paso 1: Requisitos previos
- Tener Python instalado en tu computadora

### Paso 2: Descargar el proyecto
Clona o descarga los siguientes archivos en una carpeta:
- app.py
- global_power_plant_database.csv
- requirements.txt

### Paso 3: Instalar las librerías
Abre la terminal en esa carpeta y ejecuta:
```bash
pip install -r requirements.txt

Información del estudiante

*Nombre:* Claudia Patricia Ávila Barbosa
*Universidad:* Universidad Nacional Abierta y a Distancia — UNAD
*Curso:* Programación para el analisís de datos
*Fecha:* 06 de Diciembre de 2026
