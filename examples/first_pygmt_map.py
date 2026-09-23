import pygmt
import tectonverse as tecton


# ============================================================
# 1. Read NetCDF data through TectonData
# ============================================================

data = tecton.read(
    "sample_data/sample.nc"
)

print("Data loaded successfully.")


# ============================================================
# 2. Select temperature variable
# ============================================================

temperature = data.data["temperature"]

print(
    "Variable selected:",
    temperature.name
)


# ============================================================
# 3. Select the 100 km depth slice
# ============================================================

temperature_100km = temperature.sel(
    depth=100
)

print(
    "Selected depth:",
    float(temperature_100km.depth.values),
    "km"
)

print(
    "Grid shape:",
    temperature_100km.shape
)


# ============================================================
# 4. Define map region
# ============================================================

region = [
    float(temperature_100km.longitude.min()),
    float(temperature_100km.longitude.max()),
    float(temperature_100km.latitude.min()),
    float(temperature_100km.latitude.max()),
]

print(
    "Map region:",
    region
)


# ============================================================
# 5. Create PyGMT figure
# ============================================================

fig = pygmt.Figure()


# ============================================================
# 6. Create color palette
# ============================================================

pygmt.makecpt(
    cmap="batlow",
    series=[
        float(temperature_100km.min()),
        float(temperature_100km.max()),
    ],
)


# ============================================================
# 7. Plot the temperature grid
# ============================================================

fig.grdimage(
    grid=temperature_100km,
    region=region,
    projection="M14c",
    cmap=True,
    frame=[
        "xaf5",
        "yaf5",
        '+t"Temperature at 100 km Depth"',
    ],
)


# ============================================================
# 8. Add coastline
# ============================================================

fig.coast(
    shorelines="0.8p,black",
)


# ============================================================
# 9. Add colorbar
# ============================================================

fig.colorbar(
    frame=[
        "af",
        'x+l"Temperature"',
        'y+l"K"',
    ]
)


# ============================================================
# 10. Save figure
# ============================================================

output_path = (
    "outputs/"
    "first_temperature_map.png"
)

fig.savefig(
    output_path,
    dpi=300
)

print()
print(
    "Figure created successfully!"
)

print(
    "Saved to:",
    output_path
)
