from dash import html, dcc
from utils import (
    colors,
    data
)
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import pandas as pd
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
    hovertemplate='<b>%{fullData.name}</b><br>' +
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
        hoverinfo='skip'
    )
)
cumulative_net_orders_layout.add_annotation(
    x='2018-10-01',
    y=0.75,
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
        x=['2019-03-10', '2019-03-10'],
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
        hoverinfo='skip'
    )
)
cumulative_net_orders_layout.add_annotation(
    x='2019-03-10',
    y=0.75,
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
        x=['2020-01-30', '2020-01-30'],
        y=[0, 8000],
        mode='lines',
        name='COVID-19',
        line=dict(
            width=2,
            dash='dash',
            color=colors.hex_to_rgba(colors.font_color),
        ),
        showlegend=False,
        uid='covid_line',
        hoverinfo='skip'
    )
)
cumulative_net_orders_layout.add_annotation(
    x='2020-01-30',
    y=0.75,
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
        name='2019 grounding period',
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
            x0='2019-03-10',
            x1='2020-11-18',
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

CUTOFF = pd.Timestamp('2018-10-01')  # last month before the Lion Air crash
df_trend = net_orders.copy()
df_trend['Date'] = pd.to_datetime(df_trend['Date'])
boeing = (df_trend[df_trend['Manufacturer'] == 'Boeing']
          .set_index('Date')['Cumulative Net Orders']
          .sort_index())

months = np.arange(len(boeing))
fit_mask = boeing.index <= CUTOFF

slope, intercept = np.polyfit(months[fit_mask], boeing[fit_mask], 1)
trend = pd.Series(intercept + slope * months, index=boeing.index)
pre = trend[trend.index <= CUTOFF]
post = trend[trend.index >= CUTOFF]
real_post = boeing[boeing.index >= CUTOFF]

cumulative_net_orders_layout.add_trace(go.Scatter(
    x=pre.index, y=pre, mode='lines',
    line=dict(color=colors.boeing_color, width=1.5, dash='dot'),
    legendgroup='trend', showlegend=False, hoverinfo='skip',
    visible='legendonly',
))
cumulative_net_orders_layout.add_trace(go.Scatter(
    x=real_post.index, y=real_post, mode='lines', line=dict(width=0),
    legendgroup='trend', showlegend=False, hoverinfo='skip',
    visible='legendonly',
))
cumulative_net_orders_layout.add_trace(go.Scatter(
    x=post.index, y=post, mode='lines',
    name='Boeing pre-crisis trend',
    legendgroup='trend',
    line=dict(color=colors.boeing_color, width=2.5, dash='dot'),
    fill='tonexty',
    fillcolor=colors.hex_to_rgba(colors.boeing_color, 0.12),
    hovertemplate='<b>Boeing pre-crisis trend</b><br>Expected: %{y:,.0f}<extra></extra>',
    visible='legendonly',
))

# where in the projection period the note sits (0 = Oct 2018, 1 = end)
NOTE_POS = 0.75
note_date = post.index[int(len(post) * NOTE_POS)]
note_y = (post[note_date] + real_post[note_date])/2 
cumulative_net_orders_layout.add_trace(go.Scatter(
    x=[note_date], y=[note_y],
    mode='text',
    text=["The dotted line extends Boeing's growth<br>"
          "from 2015 to 2018 in a straight line.<br>"
          "It ignores the COVID-19 slump, so the real loss<br>"
          "caused by the crisis is likely somewhat smaller."],
    textposition='middle center',
    textfont=dict(size=18, color=colors.font_color),
    legendgroup='trend', showlegend=False, hoverinfo='skip',
    visible='legendonly',
))




def layout():
    return html.Section([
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