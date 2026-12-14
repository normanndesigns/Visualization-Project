from dash import html, dcc
from utils import (
    colors,
    data
)
import plotly.graph_objects as go
import numpy as np

market_share = data.market_shares
x = list(range(len(market_share)))

airbus = market_share['Airbus Percentage'].to_numpy()
boeing = market_share['Boeing Percentage'].to_numpy()

valid = np.isfinite(airbus) & np.isfinite(boeing)
market_share_layout = go.Figure()

# Airbus
market_share_layout.add_trace(go.Scatter(
    x=x,
    y=np.where(valid, airbus, np.nan),
    mode='lines',
    name='Airbus',
    line=dict(color=colors.airbus_color, width=1),
    fill='tozeroy',
    fillcolor=colors.airbus_color,
    connectgaps=False,
    hovertemplate=(
        'Period: %{customdata}<br>'
        'Airbus: %{y:.1f}%<extra></extra>'
    ),
    customdata=market_share['Period']
))

# Boeing
market_share_layout.add_trace(go.Scatter(
    x=x,
    y=np.where(valid, 100, np.nan),
    mode='lines',
    name='Boeing',
    line=dict(color=colors.boeing_color, width=1),
    fill='tonexty',
    fillcolor=colors.boeing_color,
    connectgaps=False,
    customdata=np.column_stack([
        market_share['Period'],
        boeing
    ]),
    hovertemplate=(
        'Period: %{customdata[0]}<br>'
        'Boeing: %{customdata[1]:.1f}%<extra></extra>'
    )
))

# Unavailable data area
market_share_layout.add_trace(go.Scatter(
    x=x,
    y=np.where(~valid, 100, np.nan),
    mode='lines',
    name='Unavailable data',
    line=dict(width=0),
    fill='tozeroy',
    fillcolor='white',
    fillpattern=dict(
        shape='/',
        fgcolor='gray',
        bgcolor='white',
        size=8,
        solidity=0.3
    ),
    connectgaps=False,
    hovertemplate=(
        'Period: %{customdata}<br>'
        'Market share: Unavailable'
        '<extra></extra>'
    ),
    customdata=market_share['Period']
))

# Layout
market_share_layout.update_layout(
    title='Airbus vs Boeing - Market Share',

    xaxis=dict(
        title='Half-year period',
        tickmode='array',
        tickvals=x,
        ticktext=market_share['Period']
    ),

    yaxis=dict(
        title='Market share (%)',
        range=[0, 100],
        ticksuffix='%'
    ),

    hovermode='x unified',
    template='plotly_white',

    legend=dict(
        orientation='h',
        y=1.02,
        x=1,
        xanchor='right',
        yanchor='bottom'
    ),

    plot_bgcolor=colors.bg_color,
    paper_bgcolor=colors.bg_color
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