from pathlib import Path
import yaml

import matplotlib.pyplot as plt
import geopandas as gpd
import momepy

def main():
    street_gdf = gpd.read_file(r'.\street.gpkg')
    building_gdf = gpd.read_file(r'.\building.gpkg')

    sc = momepy.Streetscape(street_gdf, building_gdf)
    point_df = sc.point_level()

    ax = point_df.plot("sb_count", figsize=(12, 12), legend=True, markersize=0.1)
    building_gdf.plot(ax=ax, color="lightgray").set_axis_off()
    plt.show()
    point_df.to_file('point_level.gpkg')

if __name__ == "__main__":
    main()