from dash import html, dcc
from utils import (
    colors,
    data
)
import plotly.graph_objects as go

market_share = data.market_shares
market_share_layout = go.Figure()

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
    font=dict(family=colors.font_family, size=22)
)

market_share_layout.update_yaxes(
    ticklabelstandoff=10,
    range=[0, 100]
)

market_share_layout.update_xaxes(
    ticklabelstandoff=10,
    dtick="M3",
    tickformat="%Y Q%q"
)

market_share_layout.add_layout_image(
    dict(
        source='../assets/Boeing_Logo.svg',
        xref='paper',
        yref='paper',
        x=0.05,
        y=0.9,
        sizex=0.32,
        sizey=0.12,
        xanchor='left',
        yanchor='top',
        sizing='contain',
        opacity=1,
        layer='above'
    )
)

market_share_layout.add_layout_image(
    dict(
        source='../assets/Airbus_Logo.svg',
        xref='paper',
        yref='paper',
        x=0.92,
        y=0.1,
        sizex=0.20,
        sizey=0.12,
        xanchor='right',
        yanchor='bottom',
        sizing='contain',
        opacity=1,
        layer='above'
    )
)


def layout():
    return html.Section([
        dcc.Graph(
            id='Airbus_market_share',
            figure=market_share_layout,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_market_share'
    )