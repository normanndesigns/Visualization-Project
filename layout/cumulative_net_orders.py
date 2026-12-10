from dash import html, dcc
from utils import (
    colors,
    data
)
import plotly.express as px
import plotly.graph_objects as go

net_orders = data.net_orders
net_orders['Cumulative Net Orders'] = (
    net_orders.groupby('Manufacturer')['Total net orders']
    .cumsum()
)

cumulative_net_orders_layout = px.line(
    net_orders,
    x='Date',
    y='Cumulative Net Orders',
    color='Manufacturer',
    title='Cumulative Net Aircraft Orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': colors.airbus_color,
        'Boeing': colors.boeing_color
    },
)

cumulative_net_orders_layout.update_layout(
    template='plotly_white',
    hovermode="x unified",
    xaxis_title='Timeline',
    yaxis_title='Cumulative Net Orders',
    legend_title='Manufacturer',
    paper_bgcolor=colors.bg_color,
    plot_bgcolor=colors.bg_color,
    title_font=dict(size=24),
    font=dict(family=colors.font_family, size=16),
)

cumulative_net_orders_layout.update_xaxes(
    dtick="M12",
    tick0="2015-01-01",
    tickformat="%b %Y",
    ticklabelmode='period'
)

cumulative_net_orders_layout.update_traces(
    mode="lines",
    customdata=net_orders[['Cancellations']].values,
    hovertemplate=
    '<b>%{fullData.name}</b><br>' +
    'Cumulative Net Orders: %{y:,.0f}<br>' +
    'Monthly Cancellations: %{customdata[0]:,.0f}' +
    '<extra></extra>'
)

cumulative_net_orders_layout.add_trace(
    go.Scatter(
        x=['2018-10-01', '2018-10-01'],
        y=[0, 8000],
        mode='lines',
        name='Lion Air accident',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=True,
        uid='lion_line',
    )
)
cumulative_net_orders_layout.add_annotation(
    x='2018-10-01',
    y=0.55,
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

cumulative_net_orders_layout.add_trace(
    go.Scatter(
        x=['2019-03-01', '2019-03-01'],
        y=[0, 8000],
        mode='lines',
        name='Ethiopian Airlines accident',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=True,
        uid='ethiopian_line',
    )
)
cumulative_net_orders_layout.add_annotation(
    x='2019-03-01',
    y=0.55,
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

cumulative_net_orders_layout.add_trace(
    go.Scatter(
        x=['2020-03-01', '2020-03-01'],
        y=[0, 8000],
        mode='lines',
        name='COVID-19',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=True,
        uid='covid_line',
    )
)
cumulative_net_orders_layout.add_annotation(
    x='2020-03-01',
    y=0.55,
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
cumulative_net_orders_layout.add_trace(
    go.Scatter(
        x=[None],
        y=[None],
        mode='markers',
        marker=dict(
            size=12,
            color=colors.hex_to_rgba(colors.highlight_color, 0.3),
            symbol='square'
        ),
        name='2018 - 2020 Period',
        uid='period_overlay',
        showlegend=True,
        visible='legendonly',
        hoverinfo='skip'
    )
)
cumulative_net_orders_layout.add_trace(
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
cumulative_net_orders_layout.update_layout(
    shapes=[
        dict(
            type='rect',
            x0='2018-01-01',
            x1='2021-01-01',
            y0=-250,
            y1=8150,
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
            name='overlay_cum'
        ),
        dict(
            type='rect',
            x0='2020-01-30',
            x1='2023-05-05',
            y0=-250,
            y1=8150,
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
        #Airbus vs Boeing cummulative net order
        dcc.Graph(
            id='Cummulative_net_order',
            figure=cumulative_net_orders_layout,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_cancellations'
    )