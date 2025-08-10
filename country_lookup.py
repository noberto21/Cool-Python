import streamlit as st
import requests
import pydeck as pdk

st.set_page_config(page_title="Country Info Lookup", page_icon="🌍", layout="centered")

st.title("🌍 Country Info Lookup")
st.write("Enter a country name to see detailed info, map, and flag.")

# Input
country_name = st.text_input("Country Name", "")

if st.button("Get Info"):
    if country_name.strip():
        try:
            # Fetch data from REST Countries API
            url = f"https://restcountries.com/v3.1/name/{country_name.strip()}?fullText=true"
            response = requests.get(url)

            if response.status_code != 200:
                st.error(f"Country '{country_name}' not found.")
            else:
                data = response.json()[0]

                # Extract details
                name = data.get("name", {}).get("common", "N/A")
                capital = ", ".join(data.get("capital", ["N/A"]))
                population = f"{data.get('population', 0):,}"
                area = f"{data.get('area', 0):,} sq km"
                currencies = ", ".join([v.get("name", "") for v in data.get("currencies", {}).values()])
                languages = ", ".join(data.get("languages", {}).values())
                borders = ", ".join(data.get("borders", [])) if data.get("borders") else "None"
                timezones = ", ".join(data.get("timezones", []))
                region = data.get("region", "N/A")
                subregion = data.get("subregion", "N/A")
                flag_url = data.get("flags", {}).get("png", "")
                latlng = data.get("latlng", [0, 0])

                # Display flag
                if flag_url:
                    st.image(flag_url, caption=f"Flag of {name}", width=200)

                # Info table
                st.subheader(f"Information for {name}")
                st.table([
                    ["Capital", capital],
                    ["Population", population],
                    ["Area", area],
                    ["Currencies", currencies],
                    ["Languages", languages],
                    ["Borders", borders],
                    ["Timezones", timezones],
                    ["Region", region],
                    ["Subregion", subregion]
                ])

                # Map
                st.subheader("Map Location")
                map_data = [{"lat": latlng[0], "lon": latlng[1]}]
                st.pydeck_chart(pdk.Deck(
                    map_style="mapbox://styles/mapbox/streets-v11",
                    initial_view_state=pdk.ViewState(
                        latitude=latlng[0],
                        longitude=latlng[1],
                        zoom=4
                    ),
                    layers=[
                        pdk.Layer(
                            "ScatterplotLayer",
                            data=map_data,
                            get_position="[lon, lat]",
                            get_color="[200, 30, 0, 160]",
                            get_radius=50000,
                        ),
                    ],
                ))

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a country name.")
