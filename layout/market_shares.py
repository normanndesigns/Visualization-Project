from dash import html, dcc
from utils import (
    colors,
    data
)
import plotly.graph_objects as go

market_share = data.market_shares
market_share_layout = go.Figure()

# Airbus
market_share_layout.add_trace(go.Scatter(
    x=market_share['Period'],
    y=market_share['Airbus Percentage'],
    name='Airbus Market Share',
    mode='lines',
    stackgroup='one',
    line=dict(color=colors.hex_to_rgba(colors.airbus_color, 1), width=0),
    fillcolor=colors.hex_to_rgba(colors.airbus_color, 1),
    hovertemplate='%{fullData.name}: %{y:.2f}%<extra></extra>'
))

# Boeing
market_share_layout.add_trace(go.Scatter(
    x=market_share['Period'],
    y=market_share['Boeing Percentage'],
    name='Boeing Market Share',
    mode='lines',
    stackgroup='one',
    line=dict(color=colors.hex_to_rgba(colors.boeing_color, 1), width=0),
    fillcolor=colors.hex_to_rgba(colors.boeing_color, 1),
    hovertemplate='%{fullData.name}: %{y:.2f}%<extra></extra>'
))

# Layout
market_share_layout.update_layout(
    title='Airbus vs Boeing Yearly Gross Order Market Share',
    xaxis_title='Year',
    yaxis_title='Market Share (%)',
    hovermode='x unified',
    template='plotly_white',
    paper_bgcolor=colors.bg_color,
    plot_bgcolor=colors.bg_color,
    font=dict(family=colors.font_family, size=16)
)

market_share_layout.update_yaxes(
    ticklabelstandoff=10,
    range=[0, 100]
)

market_share_layout.update_xaxes(
    ticklabelstandoff=10,
    dtick=1,
    tickformat='d',
    ticklabelmode='instant'
)


def layout():
    return html.Section([
        dcc.Graph(
            id='Airbus_market_share_yearly',
            figure=market_share_layout,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_market_share_yearly'
    )