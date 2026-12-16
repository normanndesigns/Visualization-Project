from dash import html, dcc
from utils import (
    colors,
    data,
    spike_data
)
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go

net_orders = data.net_orders
net_order_layout = px.line(
    net_orders,
    x='Date',
    y='Total net orders',
    color='Manufacturer',
    title='Monthly Net Orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': colors.airbus_color,
        'Boeing': colors.boeing_color
    },
)

# Custom hover information
net_order_layout.update_layout(
    template='plotly_white',
    xaxis_title='Timeline',
    yaxis_title='Number of Net Orders',
    hovermode='closest',
    legend_title='Manufacturer',
    paper_bgcolor=colors.bg_color,
    plot_bgcolor=colors.bg_color,
    title_font=dict(size=24),
    font=dict(family=colors.font_family, size=16),
        hoverlabel=dict(
        font=dict(
            family=colors.font_family,
            size=24,
            color=colors.font_color
        ),
        bgcolor='white',
    )
)

for manufacturer, events in spike_data.spike_dates.items():
    event_dates = pd.to_datetime(
        list(events.keys()),
        format='%b %Y'
    )

    spike_dataset = net_orders[ (net_orders['Manufacturer'] == manufacturer) & (net_orders['Date'].isin(event_dates)) ]

    net_order_layout.add_trace(
        go.Scatter(
            x=spike_dataset['Date'],
            y=spike_dataset['Total net orders'],
            mode='markers',
            name=f'{manufacturer} significant spikes',
            meta=manufacturer,
            marker=dict(
                size=12,
                color=colors.airbus_color if manufacturer == 'Airbus' else colors.boeing_color,
                symbol='circle'
            ),
            hoverinfo='skip'
        )
    )

net_order_layout.update_xaxes(
    dtick="M12",
    tick0="2015-01-01",
    tickformat="%b %Y",
    ticklabelmode='period'
)

net_order_layout.update_yaxes(
    range=[-250, 1600]
)

net_order_layout.add_trace(
    go.Scatter(
        x=['2018-10-01', '2018-10-01'],
        y=[0, 950],
        mode='lines',
        name='Lion Air accident',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=True,
        uid='lion_line',
        hoverinfo='skip'
    )
)
net_order_layout.add_annotation(
    x='2018-10-01',
    y=0.4,
    xref='x',
    yref='paper',
    text='Lion Air accident: October 29, 2018',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='lion',
    font=dict(size=22, color=colors.font_color),
    visible=True,
)

net_order_layout.add_trace(
    go.Scatter(
        x=['2019-03-10', '2019-03-10'],
        y=[0, 950],
        mode='lines',
        name='Ethiopian Airlines accident',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=True,
        uid='ethiopian_line',
        hoverinfo='skip'
    )
)
net_order_layout.add_annotation(
    x='2019-03-10',
    y=0.4,
    xref='x',
    yref='paper',
    text='Ethiopian Airlines accident: March 10, 2019',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='ethiopian',
    font=dict(size=22, color=colors.font_color),
    visible=True,
)

net_order_layout.add_trace(
    go.Scatter(
        x=['2020-01-30', '2020-01-30'],
        y=[0, 950],
        mode='lines',
        name='COVID-19',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=True,
        uid='covid_line',
        hoverinfo='skip'
    )
)
net_order_layout.add_annotation(
    x='2020-01-30',
    y=0.4,
    xref='x',
    yref='paper',
    text='COVID-19',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='covid',
    font=dict(size=22, color=colors.font_color),
    visible=True,
)
net_order_layout.add_trace(
    go.Scatter(
        x=[None],
        y=[None],
        mode='markers',
        marker=dict(
            size=12,
            color=colors.hex_to_rgba(colors.highlight_color, 0.3),
            symbol='square'
        ),
        name='2019 grounding period',
        uid='period_overlay',
        showlegend=True,
        visible='legendonly',
        hoverinfo='skip',
    )
)
net_order_layout.add_trace(
    go.Scatter(
        x=[None],
        y=[None],
        mode='markers',
        marker=dict(
            size=12,
            color=colors.hex_to_rgba(colors.highlight_color, 0.3),
            symbol='square'
        ),
        name='COVID-19 Period',
        uid='covid_period_overlay',
        showlegend=True,
        visible='legendonly',
        hoverinfo='skip'
    )
)
net_order_layout.add_annotation(
    text=(
        'Grounding of the 737 MAX, from March 2019 until the US FAA<br>'
        'cleared the aircraft to fly again in November 2020. During<br>'
        'these 20 months, not a single 737 MAX was allowed to carry<br>'
        'passengers, Boeing could not deliver new ones. In 2019, Boeing<br>'
        'recorded more cancellations than new orders for the first time<br>'
        'in decades. Airbus, in contrast, continued to win large orders.'
    ),
    x=0.52,
    y=0.7,
    xref='paper',
    yref='paper',

    showarrow=True,
    ax=250,
    ay=-250,
    axref='pixel',
    ayref='pixel',
    arrowhead=2,
    arrowsize=1.5,
    arrowwidth=2,
    arrowcolor=colors.font_color,

    xanchor='center',
    yanchor='top',

    font=dict(size=20, color=colors.font_color),
    borderpad=4,
    bgcolor='rgba(255,255,255,0.8)',
    name='overlay_net',
    visible=False,
)

net_order_layout.update_layout(
    shapes=[
        dict(
            type='rect',
            x0='2019-03-10',
            x1='2020-11-18',
            y0=-250,
            y1=1700,
            xref='x',
            yref='y',
            fillcolor=colors.hex_to_rgba(colors.highlight_color, 0.1),
            opacity=1,
            line=dict(
                color='orange',
                width=0,
                dash='dash'
            ),
            layer='above',
            visible=False,
            name='overlay_net'
        ),
        dict(
            type='rect',
            x0='2020-01-30',
            x1='2023-05-05',
            y0=-250,
            y1=1700,
            xref='x',
            yref='y',
            fillcolor=colors.hex_to_rgba(colors.highlight_color, 0.1),
            opacity=1,
            line=dict(
                color='orange',
                width=0,
                dash='dash'
            ),
            layer='above',
            visible=False,
            name='overlay_covid'
        )
    ]
)


def layout():
    return html.Section([
        dcc.Graph(
            id='Net_Order',
            figure=net_order_layout,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        ),
        html.Div(
            id='net-order-info',
            style={
                'display': 'none',
                'position': 'absolute',
                'top': '100px',
                'right': '50px',
                'backgroundColor': 'white',
                'border': '1px solid #ccc',
                'borderRadius': '10px',
                'padding': '15px 20px',
                'boxShadow': '0 4px 12px rgba(0,0,0,0.15)',
                'zIndex': '1000',
                'width': '250px'
            }
        ),
        dcc.Store("graph_size", storage_type="memory"),
    ],
        className='section',
        id='section_net_orders',
        style={
            'position': 'relative'
        }
    )