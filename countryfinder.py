import plotly.express as px

country = input("Enter the Country Name: ")
data = {
    "Country": [country],
    "Population": [None],  # Placeholder for population data
    "Area": [None],  # Placeholder for area data
    "GDP": [None],  # Placeholder for GDP data
    "Happiness Index": [None], # Placeholder for happiness index data
    "Values" : [100] }
fig = px.choropleth(
    data_frame=data,
    locations="Country",
    locationmode="country names",
    color="Values",
    hover_name="Country",
    title=f"Country mao highlight: {country}",
    color_continuous_scale=px.colors.sequential.Plasma
)
fig.update_geos(
    visible=False,
    showcoastlines=True,
    coastlinecolor="Black",
    showland=True,
    landcolor="LightGray",
    showocean=True,
    oceancolor="LightBlue",
)
fig.update_layout(
    title_font=dict(size=20, color="DarkBlue"),
    coloraxis_colorbar=dict(
        title="Value",
        tickvals=[0, 50, 100],
        ticktext=["Low", "Medium", "High"],
        lenmode="fraction",
        len=0.5,
        yanchor="middle",
        y=0.5,
        xanchor="left",
        x=1.02
    )
)
fig.show()
