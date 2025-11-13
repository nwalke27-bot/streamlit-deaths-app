
# Streamlit app for Yearly Deaths by Clinic (improved with Clinic filter)
# Some code snippets assisted by ChatGPT (as requested) — see comments below.
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Yearly Deaths by Clinic", layout="wide")

st.title("Yearly Deaths by Clinic — Exploratory Dashboard")
st.markdown(
    """This app visualizes yearly births and deaths recorded at different clinics between 1841 and 1849.
Use the filters to explore trends across years and compare clinics. Findings summary is shown below the charts."""
)

@st.cache_data
def load_data(path="/mnt/data/yearly_deaths_by_clinic.csv"):
    df = pd.read_csv(path)
    return df

df = load_data()

# Ensure Year column exists and is integer
df['Year'] = df['Year'].astype(int)

st.sidebar.header("Filters")
min_year, max_year = int(df['Year'].min()), int(df['Year'].max())
year_range = st.sidebar.slider("Select year range", min_year, max_year, (min_year, max_year))

clinic_options = df['Clinic'].unique().tolist()
selected_clinics = st.sidebar.multiselect("Select clinic(s)", options=clinic_options, default=clinic_options)

filtered = df[(df['Year']>=year_range[0]) & (df['Year']<=year_range[1]) & (df['Clinic'].isin(selected_clinics))]

st.subheader("Births and Deaths over time (selected clinics)")
if not filtered.empty:
    chart_df = filtered.pivot_table(index='Year', values=['Birth','Deaths'], aggfunc='sum')
    st.line_chart(chart_df)

    st.subheader("Yearly totals by Clinic (bar chart)")
    # Show grouped bar chart of Births and Deaths per Year and Clinic
    st.bar_chart(filtered.set_index(['Year','Clinic'])[['Birth','Deaths']])

    st.markdown("""**Findings (brief):** The dataset shows variation in births and deaths across clinics and years. In general, check for years where deaths spike relative to births — these may indicate outbreaks or reporting changes. Further statistical tests could confirm significance.""")
else:
    st.info("No data for that selection. Adjust the filters.")

st.markdown("""---
*This app and several code snippets were generated with assistance from ChatGPT.*""")
