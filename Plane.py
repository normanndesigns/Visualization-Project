# Import packages
from dash import Dash, html, dcc, Input, Output
import pandas as pd
import plotly.express as px


# Initialize the app
app = Dash()

app.layout = html.Div([
    html.Iframe(
        id="plane-frame",
        src="/assets/plane.html",
        style={"width": "100%", "height": "99%", "border": "none"},
    ),
], style={"width": "100vw", "height": "100vh", "padding": "none"})


# Run the app
if __name__ == '__main__':
    app.run(debug=True, threaded=True)