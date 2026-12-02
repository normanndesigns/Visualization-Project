
# Import packages
from dash import Dash, dcc, html, Input, Output, callback, no_update, State, ctx
import copy
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from Spike_data import spike_dates
from dash.exceptions import PreventUpdate

bg_color = '#F2F0EF'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'
airbus_color = '#0044C2'
boeing_color = '#EF4DC7'
dot_color = '#EF4DC7'
# airbus_color = '#FF5722'
# boeing_color = '#0044C2'
font_family = 'LosingGrip'
font_color = '#2a3f5f'
highlight_color = '#cd00ff'

def hex_to_rgba(hex_color, alpha=1.0):
    hex_color = hex_color.lstrip('#')

    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)

    return f'RGBA({r},{g},{b},{alpha})'

airbusData = pd.read_csv('./dataset/airbus_gross_orders.csv')
boeingData = pd.read_csv('./dataset/boeing_gross_orders.csv')


# Net Orders
AirbusNetOrders = airbusData
AirbusMarketShareDataset = airbusData
AirbusMarketShareDataset['Manufacturer'] = 'Airbus'
AirbusMarketShareDatasetYearly = airbusData
AirbusMarketShareDatasetYearly['Manufacturer'] = 'Airbus'
AirbusNetOrders['Date'] = pd.to_datetime(
    AirbusNetOrders['Month'],
    format='%b %Y'
)

AirbusNetOrders = AirbusNetOrders[
    ['Date', 'Total net orders', 'Cancellations']
]
AirbusNetOrders['Manufacturer'] = 'Airbus'

# Net Orders
BoeingNetOrders = boeingData
BoeingMarketShareDataset = boeingData
BoeingMarketShareDataset['Manufacturer'] = 'Boeing'
BoeingMarketShareDatasetYearly = boeingData
BoeingMarketShareDatasetYearly['Manufacturer'] = 'Boeing'
BoeingNetOrders['Date'] = pd.to_datetime(
    BoeingNetOrders['Month'],
    format='%b %Y'
)

BoeingNetOrders = BoeingNetOrders[
    ['Date', 'Total net orders', 'Cancellations']
]
BoeingNetOrders['Manufacturer'] = 'Boeing'

netOrders = pd.concat(
    [AirbusNetOrders, BoeingNetOrders],
    ignore_index=True
)

netOrders = netOrders.loc[
    (netOrders['Date'] >= '2015-01-01') &
    (netOrders['Date'] < '2025-01-01')
].copy()

netOrders = netOrders.sort_values(
    ['Manufacturer', 'Date']
)



fig_net_orders = px.line(
    netOrders,
    x='Date',
    y='Total net orders',
    color='Manufacturer',
    title='Monthly Net Orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    },
)

# Custom hover information
fig_net_orders.update_layout(
    template='plotly_white',
    xaxis_title='Timeline',
    yaxis_title='Number of Net Orders',
    hovermode='closest',
    legend_title='Manufacturer',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
    title_font=dict(size=24),
    font=dict(family=font_family, size=16),
        hoverlabel=dict(
        font=dict(
            family=font_family,
            size=24,
            color=font_color
        ),
        bgcolor='white',
    )
)

for manufacturer, events in spike_dates.items():
    event_dates = pd.to_datetime(
        list(events.keys()),
        format='%b %Y'
    )

    spike_data = netOrders[ (netOrders['Manufacturer'] == manufacturer) & (netOrders['Date'].isin(event_dates)) ]

    fig_net_orders.add_trace(
        go.Scatter(
            x=spike_data['Date'],
            y=spike_data['Total net orders'],
            mode='markers',
            name=f'{manufacturer} significant spikes',
            meta=manufacturer,
            marker=dict(
                size=12,
                color=airbus_color if manufacturer == 'Airbus' else boeing_color,
                symbol='circle'
            ),
            hoverinfo='skip'
        )
    )

fig_net_orders.update_xaxes(
    dtick="M12",
    tick0="2015-01-01",
    tickformat="%b %Y",
    ticklabelmode='period'
)

fig_net_orders.add_trace(
    go.Scatter(
        x=['2018-10-01', '2018-10-01'],
        y=[0, 950],
        mode='lines',
        name='Lion Air accident',
        line=dict(
            width=2,
            dash='dash',
            color=hex_to_rgba(font_color),
        ),
        showlegend=True,
        uid='lion_line',
    )
)
fig_net_orders.add_annotation(
    x='2018-10-01',
    y=0.5,
    xref='x',
    yref='paper',
    text='Lion Air accident: October 29, 2018',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='lion',
    font=dict(size=22, color=font_color),
    visible=True,
)

fig_net_orders.add_trace(
    go.Scatter(
        x=['2019-03-01', '2019-03-01'],
        y=[0, 950],
        mode='lines',
        name='Ethiopian Airlines accident',
        line=dict(
            width=2,
            dash='dash',
            color=hex_to_rgba(font_color),
        ),
        showlegend=True,
        uid='ethiopian_line',
    )
)
fig_net_orders.add_annotation(
    x='2019-03-01',
    y=0.5,
    xref='x',
    yref='paper',
    text='Ethiopian Airlines accident: March 10, 2019',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='ethiopian',
    font=dict(size=22, color=font_color),
    visible=True,
)

fig_net_orders.add_trace(
    go.Scatter(
        x=['2020-03-01', '2020-03-01'],
        y=[0, 950],
        mode='lines',
        name='COVID-19',
        line=dict(
            width=2,
            dash='dash',
            color=hex_to_rgba(font_color),
        ),
        showlegend=True,
        uid='covid_line',
    )
)
fig_net_orders.add_annotation(
    x='2020-03-01',
    y=0.5,
    xref='x',
    yref='paper',
    text='COVID-19',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='covid',
    font=dict(size=22, color=font_color),
    visible=True,
)
fig_net_orders.add_trace(
    go.Scatter(
        x=[None],
        y=[None],
        mode='markers',
        marker=dict(
            size=12,
            color=hex_to_rgba(highlight_color, 0.3),
            symbol='square'
        ),
        name='2018 - 2020 period',
        uid='period_overlay',
        showlegend=True,
        visible='legendonly',
        hoverinfo='skip'
    )
)
fig_net_orders.add_annotation(
    text=(
        'The shaded area marks the grounding of the 737 MAX, from March 2019<br>'
        'until the US Federal Aviation Administration cleared the aircraft to fly<br>'
        'again in November 2020. During these 20 months, not a single 737 MAX<br>'
        'was allowed to carry passengers, and Boeing could not deliver any new ones.<br>'
        'In 2019, Boeing recorded more cancellations than new orders for the<br>'
        'first time in decades. Airbus, in contrast, continued to win large orders.'
    ),
    x='2019-07-01',
    y=1500,
    xref='x',
    yref='y',
    showarrow=False,
    yanchor='top',
    font=dict(
        size=22,
        color=font_color  # Replace with your font color variable
    ),
    borderpad=4,
    name='overlay_net',
    visible=False,
    
)
fig_net_orders.update_layout(
    shapes=[
        dict(
            type='rect',
            x0='2018-01-01',
            x1='2021-01-01',
            y0=-250,
            y1=8150,
            xref='x',
            yref='y',
            fillcolor=hex_to_rgba(highlight_color, 0.1),
            opacity=1,
            line=dict(
                color='orange',
                width=0,
                dash='dash'
            ),
            layer='above',
            visible=False,
            name='overlay_net'
        )
    ]
)








# Cummulative Net Orders
netOrders['Cumulative Net Orders'] = (
    netOrders.groupby('Manufacturer')['Total net orders']
    .cumsum()
)

fig_cumulative_net_orders = px.line(
    netOrders,
    x='Date',
    y='Cumulative Net Orders',
    color='Manufacturer',
    title='Cumulative Net Aircraft Orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    },
)

fig_cumulative_net_orders.update_layout(
    template='plotly_white',
    hovermode="x unified",
    xaxis_title='Timeline',
    yaxis_title='Cumulative Net Orders',
    legend_title='Manufacturer',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
    title_font=dict(size=24),
    font=dict(family=font_family, size=16),
)

fig_cumulative_net_orders.update_xaxes(
    dtick="M12",
    tick0="2015-01-01",
    tickformat="%b %Y",
    ticklabelmode='period'
)

fig_cumulative_net_orders.update_traces(
    mode="lines",
    customdata=netOrders[['Cancellations']].values,
    hovertemplate=
    '<b>%{fullData.name}</b><br>' +
    'Cumulative Net Orders: %{y:,.0f}<br>' +
    'Monthly Cancellations: %{customdata[0]:,.0f}' +
    '<extra></extra>'
)

fig_cumulative_net_orders.add_trace(
    go.Scatter(
        x=['2018-10-01', '2018-10-01'],
        y=[0, 8000],
        mode='lines',
        name='Lion Air accident',
        line=dict(
            width=2,
            dash='dash',
            color=hex_to_rgba(font_color),
        ),
        showlegend=True,
        uid='lion_line',
    )
)
fig_cumulative_net_orders.add_annotation(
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
    font=dict(size=22, color=font_color),
    visible=True,
)

fig_cumulative_net_orders.add_trace(
    go.Scatter(
        x=['2019-03-01', '2019-03-01'],
        y=[0, 8000],
        mode='lines',
        name='Ethiopian Airlines accident',
        line=dict(
            width=2,
            dash='dash',
            color=hex_to_rgba(font_color),
        ),
        showlegend=True,
        uid='ethiopian_line',
    )
)
fig_cumulative_net_orders.add_annotation(
    x='2019-03-01',
    y=0.75,
    xref='x',
    yref='paper',
    text='Ethiopian Airlines accident: March 10, 2019',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='ethiopian',
    font=dict(size=22, color=font_color),
    visible=True,
)

fig_cumulative_net_orders.add_trace(
    go.Scatter(
        x=['2020-03-01', '2020-03-01'],
        y=[0, 8000],
        mode='lines',
        name='COVID-19',
        line=dict(
            width=2,
            dash='dash',
            color=hex_to_rgba(font_color),
        ),
        showlegend=True,
        uid='covid_line',
    )
)
fig_cumulative_net_orders.add_annotation(
    x='2020-03-01',
    y=0.75,
    xref='x',
    yref='paper',
    text='COVID-19',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    name='covid',
    font=dict(size=22, color=font_color),
    visible=True,
)
fig_cumulative_net_orders.add_trace(
    go.Scatter(
        x=[None],
        y=[None],
        mode='markers',
        marker=dict(
            size=12,
            color=hex_to_rgba(highlight_color, 0.3),
            symbol='square'
        ),
        name='2018 - 2020 period',
        uid='period_overlay',
        showlegend=True,
        visible='legendonly',
        hoverinfo='skip'
    )
)
fig_cumulative_net_orders.update_layout(
    shapes=[
        dict(
            type='rect',
            x0='2018-01-01',
            x1='2021-01-01',
            y0=-250,
            y1=8150,
            xref='x',
            yref='y',
            fillcolor=hex_to_rgba(highlight_color, 0.1),
            opacity=1,
            line=dict(
                color='orange',
                width=0,
                dash='dash'
            ),
            layer='above',
            visible=False,
            name='overlay_cum'
        )
    ]
)






MarketShareDataset = pd.concat(
    [AirbusMarketShareDataset, BoeingMarketShareDataset],
    ignore_index=True
)

GrossOrdersGrouped = MarketShareDataset.groupby(
    ['Date', 'Manufacturer']
)['Gross orders'].sum().reset_index()



GrossOrders = GrossOrdersGrouped.pivot(
    index='Date',
    columns='Manufacturer',
    values='Gross orders'
).fillna(0)

# Calculate Airbus percentage
GrossOrders['Airbus Percentage'] = np.where(
    (GrossOrders['Airbus'] + GrossOrders['Boeing']) == 0,
    50,
    (GrossOrders['Airbus'] / (GrossOrders['Airbus'] + GrossOrders['Boeing'])) * 100
)
GrossOrders['Boeing Percentage'] = 100 - GrossOrders['Airbus Percentage']
GrossOrders = GrossOrders.reset_index()


AirbusMarketShareDataset = go.Figure()

# Airbus
AirbusMarketShareDataset.add_trace(go.Scatter(
    x=GrossOrders['Date'],
    y=GrossOrders['Airbus Percentage'],
    name='Airbus Market Share',
    mode='lines',
    stackgroup='one',
    line=dict(color=hex_to_rgba(airbus_color, 1), width=0),
    fillcolor=hex_to_rgba(airbus_color, 1),
    hovertemplate='%{fullData.name}: %{y:.2f}%<extra></extra>'
))

# Boeing
AirbusMarketShareDataset.add_trace(go.Scatter(
    x=GrossOrders['Date'],
    y=GrossOrders['Boeing Percentage'],
    name='Boeing Market Share',
    mode='lines',
    stackgroup='one',
    line=dict(color=hex_to_rgba(boeing_color, 1), width=0),
    fillcolor=hex_to_rgba(boeing_color, 1),
    hovertemplate='%{fullData.name}: %{y:.2f}%<extra></extra>'
))

AirbusMarketShareDataset.update_layout(
    title='Airbus vs Boeing Gross Order Market Share',
    xaxis_title='Month',
    yaxis_title='Market Share (%)',
    hovermode='x unified',
    template='plotly_white',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
    font=dict(family=font_family, size=16)
)

AirbusMarketShareDataset.update_yaxes(
    ticklabelstandoff=10,
    range=[0, 100]
)
AirbusMarketShareDataset.update_xaxes(
    ticklabelstandoff=10,
    dtick="M12",
    tick0="2015-01-01",
    tickformat="%b %Y",
    ticklabelmode='period'
)





MarketShareDatasetYearly = pd.concat(
    [AirbusMarketShareDatasetYearly, BoeingMarketShareDatasetYearly],
    ignore_index=True
)

# Extract year
MarketShareDatasetYearly['Year'] = pd.to_datetime(
    MarketShareDatasetYearly['Date']
).dt.year

# Group gross orders by year and manufacturer
GrossOrdersYearlyGroupedYearly = MarketShareDatasetYearly.groupby(
    ['Year', 'Manufacturer']
)['Gross orders'].sum().reset_index()

# Pivot data
GrossOrdersYearly = GrossOrdersYearlyGroupedYearly.pivot(
    index='Year',
    columns='Manufacturer',
    values='Gross orders'
).fillna(0)

# Calculate Airbus percentage
GrossOrdersYearly['Airbus Percentage'] = np.where(
    (GrossOrdersYearly['Airbus'] + GrossOrdersYearly['Boeing']) == 0,
    50,
    (GrossOrdersYearly['Airbus'] / (GrossOrdersYearly['Airbus'] + GrossOrdersYearly['Boeing'])) * 100
)

GrossOrdersYearly['Boeing Percentage'] = 100 - GrossOrdersYearly['Airbus Percentage']

GrossOrdersYearly = GrossOrdersYearly.reset_index()


# Create figure
AirbusMarketShareDatasetYearly = go.Figure()

# Airbus
AirbusMarketShareDatasetYearly.add_trace(go.Scatter(
    x=GrossOrdersYearly['Year'],
    y=GrossOrdersYearly['Airbus Percentage'],
    name='Airbus Market Share',
    mode='lines',
    stackgroup='one',
    line=dict(color=hex_to_rgba(airbus_color, 1), width=0),
    fillcolor=hex_to_rgba(airbus_color, 1),
    hovertemplate='%{fullData.name}: %{y:.2f}%<extra></extra>'
))

# Boeing
AirbusMarketShareDatasetYearly.add_trace(go.Scatter(
    x=GrossOrdersYearly['Year'],
    y=GrossOrdersYearly['Boeing Percentage'],
    name='Boeing Market Share',
    mode='lines',
    stackgroup='one',
    line=dict(color=hex_to_rgba(boeing_color, 1), width=0),
    fillcolor=hex_to_rgba(boeing_color, 1),
    hovertemplate='%{fullData.name}: %{y:.2f}%<extra></extra>'
))

# Layout
AirbusMarketShareDatasetYearly.update_layout(
    title='Airbus vs Boeing Yearly Gross Order Market Share',
    xaxis_title='Year',
    yaxis_title='Market Share (%)',
    hovermode='x unified',
    template='plotly_white',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
    font=dict(family=font_family, size=16)
)

AirbusMarketShareDatasetYearly.update_yaxes(
    ticklabelstandoff=10,
    range=[0, 100]
)

AirbusMarketShareDatasetYearly.update_xaxes(
    ticklabelstandoff=10,
    dtick=1,
    tickformat='d',
    ticklabelmode='instant'
)






app = Dash()
app.index_string = f"""
<!DOCTYPE html>
<html>
    <head>
        {{%metas%}}
        <title>Boeing 737 Max Crisis</title>
        {{%favicon%}}
        {{%css%}}

        <style>
            :root {{
            --bg_color: {bg_color};
            --grid_color: {grid_color};
            --graph_border_color: {graph_border_color};
            --airbus_color: {airbus_color};
            --boeing_color: {boeing_color};
            --font_family: {font_family};
            --font_color: {font_color};
            --highlight_color: {highlight_color};
            --dot_color: {dot_color};
            }}
        </style>
    </head>
    <body>
        {{%app_entry%}}
        <footer>
            {{%config%}}
            {{%scripts%}}
            {{%renderer%}}
        </footer>
    </body>
</html>
"""
app.layout = html.Div([
    html.Section([
        html.H1('Boeing 737 Max Crisis',
                style={
                    'borderBottom': '1px solid #999',
                    'paddingBottom': '20px',
                    'width': '60%',
                    'textAlign': 'center'
                }
                ),
        html.P('''Two families of aircraft have shaped short-haul flying for decades: Boeing's 737 and Airbus' A320. Airlines usually stick with one of them for many years, which makes every order an important win for one manufacturer and a potential loss for the other. In 2010, Airbus introduced the A320neo, a modernised version with new, more fuel-efficient engines. Boeing needed a response. Rather than developing an entirely new aircraft, it decided to upgrade the 50-year-old 737 with new engines as well. The result was the 737 MAX, a plane that looked familiar to pilots and airlines, but behaved differently in the air. On 29 October 2018, Lion Air Flight 610 crashed into the Java Sea shortly after take-off. Less than five months later, on 10 March 2019, Ethiopian Airlines Flight 302 crashed near Addis Ababa. A total of 346 people lost their lives, and the 737 MAX was grounded worldwide just days later. How could a new aircraft from one of the world's most experienced manufacturers fail twice in such a similar way? Explore the aircraft below to discover the design decisions, hidden software and organisational failures that led to the crashes.''')
    ],
        id='section_header',
        className='section'
    ),
    html.Section([
        # Aircraft iframe
        html.Iframe(
            id='plane_frame',
            src='/assets/plane.html',
            style={
                'width': '100%',
                'height': '100vh',
                'border': 'none'
            }
        )
    ],
        className='section',
        id='section_plane'
    ),
    html.Section([
        html.P('''Now the story is yours to explore. The chart below shows the monthly net orders of the Airbus A320 family and the Boeing 737 family, which means new orders minus cancellations. When a line drops below zero, more aircraft were cancelled than ordered in that month. Some months stand out because of large orders, air shows or end-of-year deals. These can cause sudden peaks and drops, so not every change is related to the 737 MAX crisis. Click on the dots to find out what happened in these months. Take a closer look at 2019 and 2020: how did airlines react to the grounding of the 737 MAX, and how did Airbus do in the same period?''')
    ],
        id='section_text_between_plane_an_graph',
        className='section'
    ),
    html.Section([
        #Airbus vs Boeing net orders
        dcc.Graph(
            id='Net_Order',
            figure=fig_net_orders,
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
    ),

    html.Section([
        #Airbus vs Boeing cummulative net order
        dcc.Graph(
            id='Cummulative_net_order',
            figure=fig_cumulative_net_orders,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_cancellations'
    ),

    html.Section([
        #Airbus vs Boeing Market Share yearly
        dcc.Graph(
            id='Airbus_market_share',
            figure=AirbusMarketShareDatasetYearly,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_market_share_yearly'
    ),

    html.Section([
        #Airbus vs Boeing Market Share monthly
        dcc.Graph(
            id='Airbus_market_share',
            figure=AirbusMarketShareDataset,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_market_share'
    ),
    # Scroll navigation
    html.Nav([
        # Up arrow
        html.Button(
            html.Span(className="scroll-up"),
                id="scroll-up",
                className="scroll-arrow",
                title="Previous section"
            ),

            # Automatically generated dots
            html.Div(id="scroll-dots", className="scroll-dots"),

            # Down arrow
            html.Button(
                html.Span(className="scroll-down"),
                id="scroll-down",
                className="scroll-arrow",
                title="Next section"
            )
        ],
        className="scroll-navigation",
    )
], style={
    'width': '100%',
    'minHeight': '100vh',
    'padding': '10px',
    'boxSizing': 'border-box',
    'display': 'flex',
    'justifyContent': 'center',
    'alignItems': 'center',
    'flexDirection': 'column',
    'padding': '0'
})



app.clientside_callback(
    """
    function(n) {
        return {
            width: window.innerWidth,
            height: window.innerHeight
        };
    }
    """,
    Output('graph_size', 'data'),
    Input('Net_Order', 'id')
)

@app.callback(
    Output('net-order-info', 'children'),
    Output('net-order-info', 'style'),
    Input('Net_Order', 'clickData'),
    State('graph_size', 'data'),
    prevent_initial_call=True
)
def display_click_data(clickData, graph_size):
    if not clickData or not graph_size:
        return no_update, no_update

    point = clickData['points'][0]

    formatted_date = pd.to_datetime(point['x']).strftime('%b %Y')
    manufacturer = "None"
    if(point['curveNumber'] == 2 or point['curveNumber'] == 0):
        manufacturer = 'Airbus'
    elif(point['curveNumber'] == 3 or point['curveNumber'] == 1):
        manufacturer = 'Boeing'

    if manufacturer == "None" or formatted_date not in spike_dates[manufacturer]:
        return no_update, no_update

    info_box = html.Div([
        html.P(
            f"{formatted_date}",
            style={'marginTop': '0', 'color': '#333'},
            className='infobox-title'
        ),
        html.Hr(
            style={'marginBottom': '5px'},
            className='infobox-dash'
        ),
        html.P([
            f"{spike_dates[manufacturer][formatted_date]['Event']}"
        ],
        style={
            'fontSize': '0.4em',
            'color': '#686868'
        },
        className='infobox-text'
        ),
        html.A([
            f"Source"
        ],
        target="_blank",
        href=spike_dates[manufacturer][formatted_date]['Source'],
        style={
            'fontSize': '0.4em'
        },
        className='infobox-link'
        ),
    ])

    translate = []
    move = []
    if(point['xPixel'] > int(4/7 * graph_size['width'])):
        translate.append('-100%')
        move.append(0)
    else:
        translate.append('0%')
        move.append(0)

    if(point['yPixel'] > int(8/10 * graph_size['height'])):
        translate.append('-100%')
        move.append(-25)
    else:
        translate.append('0%')
        move.append(25)


    info_style = {
        'display': 'block',
        'position': 'fixed',
        'left': f'{point['xPixel']+move[0]}px',
        'top': f'{point['yPixel']+move[1]}px',
        'transform': 'translate(' + translate[0] + ',' + translate[1] + ')',
        'backgroundColor': 'white',
        'border': '1px solid #ccc',
        'borderRadius': '10px',
        'padding': '15px 20px',
        'boxShadow': '0 4px 12px rgba(0,0,0,0.15)',
        'zIndex': '1000',
        'width': '250px'
    }

    return info_box, info_style


app.clientside_callback(
    """
    function(restyle_net, restyle_cumulative, figure_net, figure_cumulative) {
        const ctx = dash_clientside.callback_context;
        const triggeredId = ctx.triggered_id;
        const no_update = dash_clientside.no_update;

        let restyle_data;
        let figure;
        let annotationMap;
        
        if (triggeredId === 'Net_Order') {
            annotationMap = {
                4: 'lion',
                5: 'ethiopian',
                6: 'covid',
                7: 'overlay_net'
            };

            restyle_data = restyle_net;
            figure = figure_net;
        } 
        else if (triggeredId === 'Cummulative_net_order') {
            annotationMap = {
                2: 'lion',
                3: 'ethiopian',
                4: 'covid',
                5: 'overlay_cum'
            };
            restyle_data = restyle_cumulative;
            figure = figure_cumulative;
        } 
        else {
            return [no_update, no_update];
        }

        if (!restyle_data || !figure) {
            return [no_update, no_update];
        }

        const [changes, trace_indices] = restyle_data;
        if (!changes.visible) {
            return [no_update, no_update];
        }


        const newFigure = JSON.parse(JSON.stringify(figure));
        trace_indices.forEach((traceIndex, i) => {
            const annotationName = annotationMap[traceIndex];
            if (!annotationName) return;

            const isVisible = changes.visible[i] !== 'legendonly';
            newFigure.layout.shapes[0].visible = isVisible;
            newFigure.layout.annotations.forEach(annotation => {
                if (annotation.name === annotationName) {
                    annotation.visible = isVisible;
                }
            });

        });



        const zoomTraceIndices = triggeredId === 'Net_Order'
            ? [7]
            : [5];

        const zoomClicked = trace_indices.some(
            index => zoomTraceIndices.includes(index)
        );

        if (zoomClicked) {
            const isVisible = changes.visible[
                trace_indices.findIndex(
                    index => zoomTraceIndices.includes(index)
                )
            ] !== 'legendonly';

            if (isVisible) {
                // Zoom in
                newFigure.layout.xaxis.range = [
                    '2018-01-01',
                    '2021-01-01'
                ];

                if (triggeredId === 'Net_Order') {

                    newFigure.layout.yaxis.range = [-250, 1500];
                }

                if (triggeredId === 'Cummulative_net_order') {
                    newFigure.layout.yaxis.range = [-250, 8150];
                }

                newFigure.layout.xaxis.autorange = false;
                newFigure.layout.yaxis.autorange = false;

            } else {
                // Zoom out / restore automatic range
                newFigure.layout.xaxis.autorange = true;
                newFigure.layout.yaxis.autorange = true;

                delete newFigure.layout.xaxis.range;
                delete newFigure.layout.yaxis.range;
            }
        }



        if (triggeredId === 'Net_Order') {
            return [newFigure, no_update];
        } else {
            return [no_update, newFigure];
        }
    }
    """,
    Output('Net_Order', 'figure'),
    Output('Cummulative_net_order', 'figure'),

    Input('Net_Order', 'restyleData'),
    Input('Cummulative_net_order', 'restyleData'),

    State('Net_Order', 'figure'),
    State('Cummulative_net_order', 'figure'),

    prevent_initial_call=True
)



if __name__ == '__main__':
    app.run(debug=True, threaded=True)
