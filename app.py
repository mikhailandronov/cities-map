#!/usr/bin/env python3
"""Streamlit application for displaying cities map."""

import pandas as pd
import folium
from streamlit_folium import st_folium
import streamlit as st


def load_cities_data(csv_file: str) -> pd.DataFrame:
    """Load cities data from CSV file."""
    df = pd.read_csv(csv_file)
    return df


def create_map() -> folium.Map:
    """Create a folium map that will be auto-scaled."""
    m = folium.Map()
    return m


def fit_map_to_cities(map_obj: folium.Map, cities_df: pd.DataFrame, padding: float = 0.5) -> folium.Map:
    """Fit map bounds to show all cities with some padding."""
    min_lat = cities_df["широта"].min()
    max_lat = cities_df["широта"].max()
    min_lon = cities_df["долгота"].min()
    max_lon = cities_df["долгота"].max()

    # Add padding around the bounds
    lat_padding = (max_lat - min_lat) * padding
    lon_padding = (max_lon - min_lon) * padding

    bounds = [
        [min_lat - lat_padding, min_lon - lon_padding],
        [max_lat + lat_padding, max_lon + lon_padding]
    ]

    map_obj.fit_bounds(bounds)
    return map_obj


def add_city_markers(map_obj: folium.Map, cities_df: pd.DataFrame) -> folium.Map:
    """Add star markers for cities to the map."""
    for _, city in cities_df.iterrows():
        # Create a star-like icon using FontAwesome
        icon = folium.Icon(
            icon="star",
            prefix="fa",
            color="red",
            icon_color="yellow"
        )

        # Add marker with popup
        folium.Marker(
            location=[city["широта"], city["долгота"]],
            popup=city["название_города"],
            tooltip=city["название_города"],
            icon=icon
        ).add_to(map_obj)

    return map_obj


def main():
    """Main function for the Streamlit app."""
    st.title("🗺️ Карта городов Пермского края")
    st.write("Интерактивная карта с городами из файла cities.csv")

    # Load data
    try:
        cities_df = load_cities_data("cities.csv")
        st.success(f"Загружено {len(cities_df)} городов")

        # Display the data table
        st.subheader("Список городов:")
        st.dataframe(cities_df)

        # Create the map
        st.subheader("Карта:")
        m = create_map()

        # Add city markers
        m = add_city_markers(m, cities_df)

        # Fit map to show all cities with padding
        m = fit_map_to_cities(m, cities_df)

        # Display map in Streamlit
        st_data = st_folium(m, width=725, height=500)

        # Display clicked location if any
        if st_data.get("last_clicked"):
            st.write(f"Координаты клика: {st_data['last_clicked']}")

    except FileNotFoundError:
        st.error("Файл cities.csv не найден!")
        st.info("Убедитесь, что файл cities.csv находится в той же директории, что и приложение")
    except Exception as e:
        st.error(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
