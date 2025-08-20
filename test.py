import pandas as pd
import folium

# Load CSV
df = pd.read_csv("data.csv")

# Clean column names (strip spaces + lowercase)
df.columns = df.columns.str.strip().str.lower()

# Filter only PM10 rows
df_pm10 = df[df['pollutant_id'].str.upper() == "PM10"]

print("PM10 rows:", len(df_pm10))

# Initialize map centered on India
m = folium.Map(location=[22.0, 80.0], zoom_start=5)

# Function to color markers based on PM10 average
def get_color(pm10_value):
    if pm10_value <= 50:
        return "green"
    elif pm10_value <= 100:
        return "yellow"
    elif pm10_value <= 200:
        return "orange"
    elif pm10_value <= 300:
        return "red"
    else:
        return "purple"

# Add circle markers for PM10 data
for _, row in df_pm10.iterrows():
    folium.CircleMarker(
        location=[row['latitude'], row['longitude']],
        radius=8,
        color=get_color(row['pollutant_avg']),
        fill=True,
        fill_opacity=0.7,
        popup=f"{row['city']} ({row['station']})<br>PM10: {row['pollutant_avg']}"
    ).add_to(m)

# Save the map
m.save("pm10_map.html")
print("✅ Map saved as pm10_map.html")
