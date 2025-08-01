
import streamlit as st
import pandas as pd
import geopandas as gpd
import plotly.express as px

# Título
st.title("Distribución de ácaros en España")
st.markdown("Selecciona una especie para ver su distribución por comunidad autónoma.")

# --- Datos de prevalencia por comunidad autónoma ---
data = {
    'region': [
        'Galicia', 'Asturias', 'Cantabria', 'País Vasco', 'Navarra', 'La Rioja',
        'Aragón', 'Cataluña', 'Castilla y León', 'Castilla-La Mancha', 'Madrid',
        'Extremadura', 'Comunidad Valenciana', 'Murcia', 'Andalucía', 'Islas Baleares', 'Islas Canarias'
    ],
    'D. pteronyssinus': [97.6, 98.2, 96.5, 89.2, 58.5, 48.0, 34.6, 54.9, 43.2, 19.2, 7.7, 70.7, 49.9, 38.5, 71.1, 87.1, 88.0],
    'D. farinae':       [2.0, 1.5, 0.9, 1.1, 0.8, 0.6, 0.3, 0.3, 0.0, 0.1, 0.0, 0.5, 0.4, 0.3, 0.7, 0.2, 20.8],
    'B. tropicalis':    [1.0, 1.2, 1.3, 0.9, 1.5, 2.0, 4.5, 8.6, 5.5, 7.9, 2.4, 42.6, 43.0, 45.2, 20.5, 56.4, 37.1]
}
df = pd.DataFrame(data)
df['region'] = df['region'].str.lower()

# --- Cargar mapa geojson ---
geo_url = "https://raw.githubusercontent.com/codeforgermany/click_that_hood/main/public/data/spain-autonomous-communities.geojson"
gdf = gpd.read_file(geo_url)
gdf['name'] = gdf['name'].str.lower()

# Unificar nombres de regiones
replacements = {
    'islas baleares': 'illes balears',
    'islas canarias': 'canarias',
    'comunidad valenciana': 'comunitat valenciana',
    'país vasco': 'euskadi'
}
df['region'] = df['region'].replace({k.lower(): v.lower() for k, v in replacements.items()})

# Unir datos
merged = gdf.merge(df, left_on='name', right_on='region', how='left')

# --- Selector de especie ---
acaro = st.selectbox("Elige la especie de ácaro", ['D. pteronyssinus', 'D. farinae', 'B. tropicalis'])

# --- Crear mapa interactivo ---
fig = px.choropleth(
    merged,
    geojson=merged.geometry,
    locations=merged.index,
    color=acaro,
    color_continuous_scale="YlOrRd",
    labels={acaro: "% de muestras"},
    hover_name="region",
    title=f"Distribución de {acaro} en España",
)

fig.update_geos(fitbounds="locations", visible=False)
st.plotly_chart(fig, use_container_width=True)
