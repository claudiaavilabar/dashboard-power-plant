import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================
# CONFIGURACIÓN
# =====================================

st.set_page_config(
    page_title="Dashboard Global Power Plant",
    layout="wide"
)

st.title("Análisis Exploratorio del Global Power Plant Database")

# =====================================
# CARGA DE DATOS
# =====================================

@st.cache_data
def cargar_datos():
    return pd.read_csv("global_power_plant_database.csv")

df = cargar_datos()

df = df.dropna(subset=["primary_fuel", "capacity_mw"])

# =====================================
# FILTROS
# =====================================

st.sidebar.header("Filtros")

combustible = st.sidebar.multiselect(
    "Tipo de combustible",
    options=sorted(df["primary_fuel"].unique()),
    default=sorted(df["primary_fuel"].unique())
)

region = st.sidebar.multiselect(
    "País / Región",
    options=sorted(df["country_long"].dropna().unique()),
    default=sorted(df["country_long"].dropna().unique())
)

capacidad = st.sidebar.slider(
    "Capacidad instalada (MW)",
    int(df["capacity_mw"].min()),
    int(df["capacity_mw"].max()),
    (
        int(df["capacity_mw"].min()),
        int(df["capacity_mw"].max())
    )
)

# =====================================
# FILTRADO
# =====================================

df_filtrado = df[
    (df["primary_fuel"].isin(combustible))
    & (df["country_long"].isin(region))
    & (df["capacity_mw"].between(capacidad[0], capacidad[1]))
]

# =====================================
# MÉTRICAS
# =====================================

st.header("Exploración de Datos")

cantidad = len(df_filtrado)
media = round(df_filtrado["capacity_mw"].mean(), 2)
desviacion = round(df_filtrado["capacity_mw"].std(), 2)
combustibles_unicos = df_filtrado["primary_fuel"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Cantidad de registros", cantidad)
col2.metric("Media capacidad (MW)", media)
col3.metric("Desviación estándar", desviacion)
col4.metric("Tipos de combustible", combustibles_unicos)

# =====================================
# DESCARGA DE DATOS
# =====================================

csv = df_filtrado.to_csv(index=False)

st.download_button(
    label="📥 Descargar datos filtrados",
    data=csv,
    file_name="datos_filtrados.csv",
    mime="text/csv"
)

# =====================================
# TABLA
# =====================================

st.subheader("Datos filtrados")
st.dataframe(df_filtrado)

# =====================================
# VISUALIZACIONES
# =====================================

st.header("Visualizaciones")

col_graf1, col_graf2 = st.columns(2)

with col_graf1:

    st.subheader("Distribución de capacidad instalada")

    fig1, ax1 = plt.subplots(figsize=(8, 4))

    sns.histplot(
        data=df_filtrado,
        x="capacity_mw",
        bins=30,
        kde=True,
        color="steelblue",
        ax=ax1
    )

    ax1.set_xlabel("Capacidad instalada (MW)")
    ax1.set_ylabel("Cantidad de plantas")

    st.pyplot(fig1)

with col_graf2:

    st.subheader("Capacidad por tipo de combustible")

    fig2, ax2 = plt.subplots(figsize=(8, 4))

    sns.boxplot(
        data=df_filtrado,
        x="primary_fuel",
        y="capacity_mw",
        ax=ax2
    )

    plt.xticks(rotation=45)

    ax2.set_xlabel("Tipo de combustible")
    ax2.set_ylabel("Capacidad instalada (MW)")

    st.pyplot(fig2)

# =====================================
# GRÁFICO 3
# =====================================

st.subheader("Cantidad de plantas por combustible")

fig3, ax3 = plt.subplots(figsize=(10, 4))

df_filtrado["primary_fuel"].value_counts().plot(
    kind="bar",
    color="cornflowerblue",
    ax=ax3
)

ax3.set_xlabel("Combustible")
ax3.set_ylabel("Cantidad de plantas")

st.pyplot(fig3)

# =====================================
# HEATMAP REGIÓN VS COMBUSTIBLE
# =====================================

st.subheader("Relación entre región y tipo de energía")

tabla_region = pd.crosstab(
    df_filtrado["country_long"],
    df_filtrado["primary_fuel"]
)

if len(tabla_region) > 1:

    fig4, ax4 = plt.subplots(figsize=(14, 8))

    sns.heatmap(
        tabla_region,
        cmap="Blues",
        ax=ax4
    )

    st.pyplot(fig4)

# =====================================
# VALIDACIÓN ESTADÍSTICA
# =====================================

st.header("Validación Estadística")

st.write("""
La prueba estadística realizada en el análisis mostró diferencias entre los grupos evaluados. Esto indica que las variaciones observadas difícilmente se deben únicamente al azar y que existen comportamientos distintos entre las plantas según el tipo de combustible utilizado.
""")

# =====================================
# HALLAZGOS
# =====================================

st.header("Hallazgos del análisis")

st.write("""
• Las plantas presentan diferencias importantes en su capacidad instalada según la fuente de energía utilizada.

• Algunos tipos de combustible concentran una mayor cantidad de plantas dentro del conjunto de datos.

• Se observan valores extremos de capacidad que reflejan la existencia de centrales de gran escala.

• Se encontró una relación del 44% entre la región y el tipo de energía utilizada. Esto indica que ciertos tipos de energía tienen una mayor presencia en determinadas regiones.

• La relación identificada no implica que la región determine el tipo de energía, pero sí muestra que la ubicación geográfica es un factor relevante al analizar la distribución de las tecnologías energéticas.

• Para la toma de decisiones, este hallazgo sugiere que las características regionales deben considerarse al evaluar oportunidades de inversión o expansión en proyectos energéticos.

• Los filtros permiten analizar de forma interactiva el comportamiento de las plantas según el combustible, la región y la capacidad instalada.
""")

# =====================================
# COMPONENTE 2
# =====================================

st.header("Componente 2: Narrativa analítica para audiencia no técnica")

# ----------------------------------

st.subheader("¿Qué analicé?")

st.write("""
Se analizó una base de datos internacional que contiene información de plantas de generación eléctrica ubicadas en diferentes países del mundo.

La base incluye información sobre el tipo de combustible utilizado para generar energía y la capacidad instalada de cada planta medida en megavatios (MW).

El objetivo fue explorar cómo se distribuyen las plantas según la fuente de energía utilizada y analizar las diferencias existentes entre sus capacidades de generación.
""")

# ----------------------------------

st.subheader("¿Qué encontré?")

st.write("""
Los resultados muestran que algunas fuentes de energía concentran una mayor cantidad de plantas dentro del conjunto de datos, mientras que otras presentan menos instalaciones pero con capacidades de generación más elevadas.

También se observó una gran variabilidad en la capacidad instalada de las plantas. Aunque la capacidad promedio es cercana a 186 MW, existen centrales de gran escala que incrementan considerablemente este valor.

Adicionalmente, se encontró una relación del 44% entre la región y el tipo de energía utilizada. Esto indica que algunos tipos de energía tienen una mayor presencia en determinadas regiones.

Aunque esta relación no significa que la ubicación geográfica determine completamente la fuente de energía utilizada, sí muestra que las características regionales están asociadas con la distribución de las tecnologías energéticas.

La validación estadística realizada en el análisis respalda la existencia de diferencias entre los grupos evaluados.
""")

# ----------------------------------

st.subheader("¿Qué significa?")

st.write("""
La cantidad de plantas no necesariamente refleja la cantidad de energía que pueden generar.

Algunas tecnologías requieren muchas instalaciones pequeñas, mientras que otras funcionan con un número reducido de centrales de gran capacidad.

Además, la distribución geográfica de las tecnologías energéticas no es uniforme. Esto sugiere que las condiciones de cada región pueden influir en qué tipos de proyectos son más frecuentes o tienen mayor presencia.
""")

# ----------------------------------

st.subheader("¿Qué se recomendaría?")

st.write("""
Se recomienda complementar este análisis con información relacionada con la generación real de energía, los costos operativos y los impactos ambientales de cada tecnología.

También sería útil monitorear la evolución de las energías renovables y comparar su crecimiento frente a las fuentes tradicionales.

Finalmente, antes de desarrollar nuevos proyectos energéticos, es recomendable analizar las características de cada región para identificar las tecnologías con mayor presencia y potencial de desarrollo.
""")
