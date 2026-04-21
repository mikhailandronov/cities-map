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


def create_map(center: list[float], zoom_start: int = 5) -> folium.Map:
    """Create a folium map centered on the specified location."""
    m = folium.Map(location=center, zoom_start=zoom_start)
    return m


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

        # Create map centered on Russia
        # Central Russia coordinates
        russia_center = [61.5, 105.0]

        # Create the map
        st.subheader("Карта:")
        m = create_map(russia_center, zoom_start=3)

        # Add city markers
        m = add_city_markers(m, cities_df)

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
