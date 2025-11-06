import pandas as pd
import numpy as np
import plotly.express as px
from IPython.display import Image

weather = pd.DataFrame({
    'city': ['Paris', 'Nice', 'Lyon', 'Bordeaux', 'Strasbourg'],
    'lat': [48.8566, 43.7102, 45.7640, 44.8378, 48.5734],
    'lon': [2.3522, 7.2620, 4.8357, -0.5792, 7.7521]
})

np.random.seed(0)
weather['temp'] = np.random.uniform(18, 28, size=5)
weather['humidity'] = np.random.uniform(40, 80, size=5)
weather['rain'] = np.random.uniform(0, 5, size=5)

weather['weather_score'] = (
    weather['temp'] - (weather['humidity'] * 0.05) - (weather['rain'] * 0.2)
).round(2)

top5 = weather.sort_values(by='weather_score', ascending=False).head(5)

top5['hover'] = top5.apply(lambda row: f"""
{row['city']}
Score météo : {row['weather_score']}
Temp : {row['temp']:.1f}°C | Humidité : {row['humidity']:.0f}% | Pluie : {row['rain']:.1f} mm
""", axis=1)
hotel = []

fig = px.scatter_mapbox(
    top5,
    lat='lat',
    lon='lon',
    hover_name='city',
    hover_data={'lat': False, 'lon': False, 'hover': True},
    zoom=4,
    height=600
)
fig.update_traces(marker=dict(size=14, color='orange'))
fig.update_layout(mapbox_style='open-street-map', title='Top 5 Villes – Météo idéale')
fig.show()

Image("mapweather.png")
Image("maphotels.png")

//on a donc fait jusqu'au step 4 manque de temps pour le reste...





