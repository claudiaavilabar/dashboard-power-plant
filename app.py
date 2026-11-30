import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de la página
st.set_page_config(
    page_title="Dashboard Global Power Plant",
    layout="wide"
)

# Título
st.title("Análisis Exploratorio del Global Power Plant Database")

# Cargar datos
df = pd.read_csv("global_power_plant_database.csv")

# Eliminar registros nulos necesarios
df = df.dropna(subset=["primary_fuel", "capacity_mw"])

# =====================
# SIDEBAR - FILTROS
# =====================

st.sidebar.header("Filtros")

combustible = st.sidebar.multiselect(
    "Tipo de combustible",
    options=sorted(df["primary_fuel"].unique()),
    default=sorted(df["primary_fuel"].unique())
)

capacidad = st.sidebar.slider(
    "Capacidad (MW)",
    int(df["capacity_mw"].min()),
    int(df["capacity_mw"].max()),
    (
        int(df["capacity_mw"].min()),
        int(df["capacity_mw"].max())
    )
)

# Aplicar filtros
df_filtrado = df[
    (df["primary_fuel"].isin(combustible)) &
    (df["capacity_mw"].between(capacidad[0], capacidad[1]))
]

# =====================
# MÉTRICAS
# =====================

st.header("Exploración de Datos")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Cantidad de registros",
    len(df_filtrado)
)

col2.metric(
    "Media capacidad (MW)",
    round(df_filtrado["capacity_mw"].mean(), 2)
)

col3.metric(
    "Desviación estándar",
    round(df_filtrado["capacity_mw"].std(), 2)
)

# =====================
# TABLA
# =====================

st.subheader("Datos filtrados")

st.dataframe(df_filtrado)

# =====================
# VISUALIZACIÓN 1
# =====================

st.subheader("Distribución de la capacidad instalada")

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

# =====================
# VISUALIZACIÓN 2
# =====================

st.subheader("Capacidad por tipo de combustible")

fig2, ax2 = plt.subplots(figsize=(10, 5))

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

# =====================
# VISUALIZACIÓN 3
# =====================

st.subheader("Cantidad de plantas por combustible")

fig3, ax3 = plt.subplots(figsize=(8, 4))

df_filtrado["primary_fuel"].value_counts().plot(
    kind="bar",
    color="cornflowerblue",
    ax=ax3
)

ax3.set_xlabel("Combustible")
ax3.set_ylabel("Cantidad de plantas")

st.pyplot(fig3)

# =====================
# VALIDACIÓN ESTADÍSTICA
# =====================

st.header("Validación Estadística")

st.write("""
La prueba estadística realizada en el análisis mostró que existen diferencias
entre los grupos evaluados. Esto indica que las variaciones observadas no
parecen ocurrir únicamente por azar y sugieren que el tipo de combustible
está asociado a diferencias en las características de las plantas analizadas.
""")

# =====================
# HALLAZGOS
# =====================

st.header("Hallazgos del análisis")

st.write("""
• Las plantas presentan diferencias importantes en su capacidad instalada según la fuente de energía utilizada.

• Algunos tipos de combustible concentran una mayor cantidad de plantas dentro del conjunto de datos.

• Se observan valores extremos de capacidad que reflejan la existencia de centrales de gran escala.

• Se encontró una relación del 44% entre la región y el tipo de energía, lo que indica que la distribución de las tecnologías energéticas varía entre regiones.

• Los filtros permiten analizar de forma interactiva el comportamiento de las plantas según el combustible y la capacidad instalada.
""")

# =====================
# COMPONENTE 2
# =====================

st.header("Componente 2: Narrativa analítica para audiencia no técnica")

st.subheader("¿Qué analicé?")

st.write("""
Se analizó una base de datos internacional que contiene información de 29.910 plantas de generación eléctrica ubicadas en diferentes países del mundo. La base incluye información sobre el tipo de combustible utilizado para generar energía y la capacidad instalada de cada planta medida en megavatios (MW).

El objetivo fue explorar cómo se distribuyen las plantas según la fuente de energía utilizada y analizar las diferencias existentes entre sus capacidades de generación.
""")

st.subheader("¿Qué encontré?")

st.write("""
Los resultados muestran que algunas fuentes de energía concentran una mayor cantidad de plantas dentro del conjunto de datos, mientras que otras presentan menos instalaciones, pero con capacidades de generación más elevadas.

También se observó una gran variabilidad en la capacidad instalada de las plantas. Aunque la capacidad promedio es de 186,29 MW, existen centrales de gran escala que incrementan considerablemente este valor. Además, la distribución de las capacidades no es uniforme entre los diferentes tipos de combustible.

Adicionalmente, se encontró una relación del 44% entre la región y el tipo de energía de las plantas analizadas. Esto significa que existe una asociación apreciable entre ambas variables, aunque una no explica completamente a la otra.

Para una organización interesada en proyectos energéticos, este resultado indica que la distribución de las tecnologías energéticas no es la misma en todas las regiones. Por ello, antes de realizar inversiones o desarrollar nuevos proyectos, es recomendable analizar las características de cada zona y los tipos de energía que tienen mayor presencia en ella.

La validación estadística realizada en el análisis mostró diferencias entre los grupos evaluados, lo que respalda la existencia de comportamientos distintos según la fuente de energía utilizada.
""")

st.subheader("¿Qué significa?")

st.write("""
Estos resultados indican que la cantidad de plantas no necesariamente refleja la cantidad de energía que pueden generar. Algunas tecnologías requieren muchas instalaciones de menor tamaño, mientras que otras dependen de un número reducido de centrales con una capacidad mucho mayor.

Las diferencias identificadas sugieren que cada fuente de energía tiene características particulares y cumple funciones diferentes dentro de los sistemas de generación eléctrica.
""")

st.subheader("¿Qué se recomendaría?")

st.write("""
Se recomienda complementar este análisis con información relacionada con la producción real de energía, los costos operativos y los impactos ambientales de cada tecnología.

También sería útil continuar monitoreando el crecimiento de las energías renovables y comparar su participación frente a las fuentes tradicionales para apoyar la toma de decisiones basadas en evidencia.

Finalmente, se recomienda utilizar los filtros del dashboard para analizar diferentes grupos de plantas y comprender mejor las diferencias entre tecnologías energéticas.
""")
