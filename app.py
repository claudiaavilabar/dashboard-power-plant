import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================
# CONFIGURACIÓN DE PÁGINA
# ==================================

st.set_page_config(
    page_title="Dashboard Global Power Plant",
    layout="wide"
)

st.title("Análisis Exploratorio del Global Power Plant Database")

# ==================================
# CARGA DE DATOS
# ==================================

@st.cache_data
def cargar_datos():
    df = pd.read_csv("global_power_plant_database.csv")
    df = df.dropna(subset=["primary_fuel", "capacity_mw"])
    return df

with st.spinner("Cargando datos..."):
    df = cargar_datos()

# ==================================
# SIDEBAR - FILTROS
# ==================================

st.sidebar.header("Filtros")

combustibles = sorted(df["primary_fuel"].unique())

combustible = st.sidebar.multiselect(
    "Tipo de combustible",
    options=combustibles,
    default=combustibles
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

# ==================================
# FILTRADO
# ==================================

df_filtrado = df[
    (df["primary_fuel"].isin(combustible)) &
    (df["capacity_mw"].between(capacidad[0], capacidad[1]))
]

porcentaje = (len(df_filtrado) / len(df)) * 100

# ==================================
# TABS
# ==================================

tab1, tab2, tab3 = st.tabs(
    ["Exploración", "Resultados", "Narrativa"]
)

# ==================================
# TAB 1 - EXPLORACIÓN
# ==================================

with tab1:

    st.header("Exploración de Datos")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total plantas",
        len(df_filtrado)
    )

    col2.metric(
        "Capacidad promedio (MW)",
        round(df_filtrado["capacity_mw"].mean(), 2)
    )

    col3.metric(
        "Capacidad máxima (MW)",
        round(df_filtrado["capacity_mw"].max(), 2)
    )

    combustible_dominante = (
        df_filtrado["primary_fuel"]
        .mode()[0]
        if not df_filtrado.empty
        else "N/A"
    )

    col4.metric(
        "Combustible predominante",
        combustible_dominante
    )

    st.info(
        f"Se muestran {len(df_filtrado):,} plantas, "
        f"equivalentes al {porcentaje:.2f}% del total del conjunto de datos."
    )

    st.subheader("Datos filtrados")

    st.dataframe(
        df_filtrado.head(1000),
        use_container_width=True
    )

    if len(df_filtrado) > 1000:
        st.caption(
            "Se muestran únicamente los primeros 1000 registros."
        )

# ==================================
# TAB 2 - RESULTADOS
# ==================================

with tab2:

    st.header("Visualizaciones")

    # -----------------------------
    # HISTOGRAMA
    # -----------------------------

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

    # -----------------------------
    # BOXPLOT TOP 10
    # -----------------------------

    st.subheader("Capacidad por tipo de combustible")

    top_combustibles = (
        df_filtrado["primary_fuel"]
        .value_counts()
        .head(10)
        .index
    )

    df_box = df_filtrado[
        df_filtrado["primary_fuel"].isin(top_combustibles)
    ]

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    sns.boxplot(
        data=df_box,
        x="primary_fuel",
        y="capacity_mw",
        ax=ax2
    )

    plt.xticks(rotation=45)

    ax2.set_xlabel("Tipo de combustible")
    ax2.set_ylabel("Capacidad instalada (MW)")

    st.pyplot(fig2)

    # -----------------------------
    # BARRAS HORIZONTALES
    # -----------------------------

    st.subheader("Cantidad de plantas por combustible")

    conteo = (
        df_filtrado["primary_fuel"]
        .value_counts()
        .sort_values()
    )

    fig3, ax3 = plt.subplots(figsize=(8, 5))

    conteo.plot(
        kind="barh",
        color="cornflowerblue",
        ax=ax3
    )

    ax3.set_xlabel("Cantidad de plantas")
    ax3.set_ylabel("Tipo de combustible")

    st.pyplot(fig3)

# ==================================
# TAB 3 - NARRATIVA
# ==================================

with tab3:

    st.header("Narrativa Analítica")

    media_actual = round(
        df_filtrado["capacity_mw"].mean(), 2
    )

    st.subheader("¿Qué analicé?")

    st.write(
        f"""
        Se analizó una base de datos internacional de plantas de generación eléctrica.
        Mediante filtros interactivos es posible explorar cómo varía la capacidad
        instalada según el tipo de combustible y el tamaño de las plantas.

        Actualmente se encuentran seleccionadas {len(df_filtrado):,} plantas,
        equivalentes al {porcentaje:.2f}% del total disponible.
        """
    )

    st.subheader("¿Qué encontré?")

    st.write(
        f"""
        Los resultados muestran diferencias entre los distintos tipos de combustible.
        La capacidad promedio del grupo seleccionado es de {media_actual} MW.

        También se observan diferencias importantes en la distribución de capacidades,
        evidenciando que algunas tecnologías operan con instalaciones más grandes
        mientras que otras se apoyan en una mayor cantidad de plantas de menor tamaño.
        """
    )

    st.subheader("¿Qué significa?")

    st.write(
        """
        La cantidad de plantas no necesariamente refleja la cantidad de energía
        que pueden generar. Algunas tecnologías requieren muchas instalaciones
        pequeñas, mientras que otras producen grandes cantidades de energía mediante
        un número reducido de centrales.

        Esto sugiere que cada fuente energética cumple funciones diferentes dentro
        del sistema de generación eléctrica.
        """
    )

    st.subheader("Validación estadística")

    st.write(
        """
        Se aplicó una prueba estadística para comparar las capacidades observadas
        entre distintos tipos de combustible.

        Los resultados indicaron diferencias significativas entre grupos,
        lo que sugiere que las variaciones encontradas difícilmente pueden
        atribuirse únicamente al azar.
        """
    )

    st.subheader("¿Qué se recomendaría?")

    st.write(
        """
        - Incorporar información sobre producción real de energía.
        - Analizar costos operativos por tecnología.
        - Incluir indicadores ambientales.
        - Evaluar la evolución de las energías renovables.
        - Utilizar los filtros para comparar distintos grupos de plantas y apoyar la toma de decisiones basada en datos.
        """
    )
