import folium
from geopy.distance import geodesic

# Daftar stasiun
stations = {
    "MS_Pulau_Ular": [-5.92068, 105.88097],  # Master
    "S1_Banyuwangi": [-8.21906, 114.36910],  # Secondary
    "S2_Batam": [1.04560, 104.03050],        # Secondary
    "S3_Pontianak": [0.02260, 109.34100],    # Secondary
    "RX_Semarang": [-6.97110, 110.42000]     # Receiver
}

# Peta dengan tampilan terang
m = folium.Map(location=[-2, 112], zoom_start=5, tiles="CartoDB positron")

# Marker untuk tiap stasiun dengan warna berbeda
for name, coord in stations.items():
    if "MS" in name:
        color = "red"  # Master station
    elif "RX" in name:
        color = "green"  # Receiver
    else:
        color = "blue"  # Secondary
    folium.Marker(
        location=coord,
        popup=name,
        icon=folium.Icon(color=color)
    ).add_to(m)

# Lingkaran radius 1000 km
for name, coord in stations.items():
    folium.Circle(
        location=coord,
        radius=1000000,  # 1000 km
        color="gray",
        fill=True,
        fill_opacity=0.1
    ).add_to(m)

# Hubungan antar stasiun (chain)
pairs = [
    ("MS_Pulau_Ular", "S1_Banyuwangi"),
    ("MS_Pulau_Ular", "S2_Batam"),
    ("MS_Pulau_Ular", "S3_Pontianak"),
    ("S1_Banyuwangi", "RX_Semarang"),
    ("S2_Batam", "S3_Pontianak"),
    ("S3_Pontianak", "RX_Semarang")
]

for a, b in pairs:
    folium.PolyLine(
        locations=[stations[a], stations[b]],
        color="orange",
        weight=2,
        opacity=0.8
    ).add_to(m)

# Simpan hasil
m.save("loran_chain.html")
print("✅ Peta berhasil dibuat: loran_chain.html")
