import geocoder
import folium
from datetime import datetime

def get_current_location():
    g = geocoder.ip('me')
    return g.lat, g.lng

def create_map(lat, lng):
    m = folium.Map(location=[lat, lng], zoom_start=15)
    folium.Marker([lat, lng], popup=f"Current: {datetime.now()}").add_to(m)
    m.save('track_map.html')
    print("Map saved as track_map.html")

if __name__ == "__main__":
    lat, lng = get_current_location()
    print(f"Your location: {lat}, {lng}")
    create_map(lat, lng)
