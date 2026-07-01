from pathlib import Path

import geopandas
import pandas as pd

lake_dir = Path(__file__).resolve().parents[2] / "data_lake" / "bronze" / "respiratory_disease_pyshiny"

gdf = geopandas.read_file(lake_dir / "countries.geojson")

# important not to use `to_dict()` methid
json = eval(gdf.set_index("id").to_json())

ids = list(map(lambda feature: feature["id"], json["features"]))
types = list(
    map(lambda feature: feature["geometry"]["type"], json["features"])
)
coordinates = list(
    map(lambda feature: feature["geometry"]["coordinates"], json["features"])
)

df = pd.DataFrame({"id": ids, "type": types, "coordinates": coordinates})
df.to_csv(lake_dir / "countries.csv", index=False)
