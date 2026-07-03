import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Dashboard", layout="wide")

st.title("Dashboard de Ventas")

# =========================
# DATA
# =========================
df = pd.read_csv("Resultados_Mineria_Datos.csv")

# =========================
# FILTROS
# =========================
st.sidebar.header("Filtros")

region = st.sidebar.selectbox("Región", ["Todas"] + list(df["Region"].unique()))
categoria = st.sidebar.selectbox("Categoría", ["Todas"] + list(df["Product Category"].unique()))

datos = df.copy()

if region != "Todas":
    datos = datos[datos["Region"] == region]

if categoria != "Todas":
    datos = datos[datos["Product Category"] == categoria]

# =========================
# KPIs
# =========================
col1, col2, col3 = st.columns(3)

col1.metric("Ventas Totales", f"{datos['Total Revenue'].sum():,.0f}")
col2.metric("Unidades Vendidas", f"{datos['Units Sold'].sum():,.0f}")
col3.metric("Promedio Ventas", f"{datos['Total Revenue'].mean():,.0f}")

st.markdown("---")

# =========================
# GRÁFICOS
# =========================

col1, col2 = st.columns(2)

# Barras categoría
fig1 = px.bar(
    datos.groupby("Product Category", as_index=False)["Total Revenue"].sum(),
    x="Product Category",
    y="Total Revenue",
    title="Ingresos por Categoría",
    color="Product Category",
    color_discrete_sequence=[
        "#4E79A7",
        "#F28E2B",
        "#E15759",
        "#76B7B2",
        "#59A14F",
        "#EDC948"
    ]
)
col1.plotly_chart(fig1, use_container_width=True)

# Barras región
fig2 = px.bar(
    datos.groupby("Region", as_index=False)["Total Revenue"].sum(),
    x="Region",
    y="Total Revenue",
    title="Ingresos por Región",
    color="Region"
)

col2.plotly_chart(fig2, use_container_width=True)

# Línea meses
mes_df = datos.groupby("Month")["Total Revenue"].sum().reset_index()
mes_df = mes_df.sort_values("Month")

fig3 = px.line(
    datos.groupby("Month", as_index=False)["Total Revenue"].sum(),
    x="Month",
    y="Total Revenue",
    title="Ventas por Mes"
)

fig3.update_traces(
    line=dict(color="red", width=4)  #aquí cambias el color
)

st.plotly_chart(fig3, use_container_width=True)

# Pie top productos
top = datos.groupby("Product Name", as_index=False)["Units Sold"].sum().sort_values("Units Sold", ascending=False).head(10)

fig4 = px.pie(top, names="Product Name", values="Units Sold", title="Top Productos")

st.plotly_chart(fig4, use_container_width=True)

# Tabla
st.markdown("---")
st.subheader("Datos filtrados")
st.dataframe(datos)