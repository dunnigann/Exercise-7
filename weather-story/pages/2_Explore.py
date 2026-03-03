import streamlit as st
from utils.io import load_weather
import altair as alt
from charts.charts import base_theme, chart_dashboard, chart_interactive_scatter_brush

st.set_page_config(page_title="Explore", layout="wide")

alt.themes.register("project", base_theme)
alt.themes.enable("project")

df = load_weather()

st.title("Interactive Exploratory View")
st.write("Use interaction to validate and extend the story—focus on one weather type, then zoom into a time window.")

st.altair_chart(chart_dashboard(df), use_container_width=True)

st.header("New interactive view: brush extremes")
st.write("Select a weather type, then brush a region of the scatterplot to see how temperature and precipitation distributions change for the selected subset.")
st.altair_chart(chart_interactive_scatter_brush(df), use_container_width=True)


st.markdown("**Guided prompts:**")
st.write("- Filter to one weather type (e.g., `sun`, `rain`)—does the temperature distribution shift?")
st.write("- Brush a specific year—do extremes cluster in particular periods?")
st.write("- Compare histogram shape across weather types—what changes most: center, spread, or tails?")