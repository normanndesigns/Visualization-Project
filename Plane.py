
# Import packages
from dash import Dash, dcc, html, Input, Output, callback, no_update, State, ctx
import copy
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from Spike_data import spike_dates

bg_color = '#F2F0EF'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'
# airbus_color = '#0044C2'
# boeing_color = '#EF4DC7'
airbus_color = '#FF5722'
boeing_color = '#0044C2'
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
    title='Monthly net orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    }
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

fig_net_orders.add_vline(
    x='2018-10-01',
    line_width=2,
    line_dash='dash',
    line_color=hex_to_rgba(font_color),
)
fig_net_orders.add_annotation(
    x='2018-10-01',
    y=0.8,
    xref='x',
    yref='paper',
    text='Lion Air accident: October 29, 2018',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    font=dict(size=22, color='black')
)


fig_net_orders.add_vline(
    x='2019-03-01',
    line_width=2,
    line_dash='dash',
    line_color=hex_to_rgba(font_color),
)
fig_net_orders.add_annotation(
    x='2019-03-01',
    y=0.8,
    xref='x',
    yref='paper',
    text='Ethiopian Airlines accident: March 10, 2019',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    font=dict(size=22, color='black')
)


fig_net_orders.add_vline(
    x='2020-01-01',
    line_width=2,
    line_dash='dash',
    line_color=hex_to_rgba(font_color),
)
fig_net_orders.add_annotation(
    x='2020-01-01',
    y=0.8,
    xref='x',
    yref='paper',
    text='COVID-19',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    font=dict(size=22, color='black')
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
    # annotations=[dict(
    #     text=(
    #         'This overlay represents the 2018–2020 period.<br>'
    #         'The Boeing 737 MAX crashes occurred during this period,<br>'
    #         'followed by the COVID-19 pandemic.'
    #     ),
    #     x='2019-07-01',
    #     y=7700,
    #     xref='x',
    #     yref='y',
    #     showarrow=False,
    #     xanchor='center',
    #     yanchor='top',
    #     align='center',
    #     font=dict(
    #         size=22,
    #         color='black'
    #     ),
    #     borderpad=4
    # )]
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

fig_cumulative_net_orders.add_vline(
    x='2018-10-01',
    line_width=2,
    line_dash='dash',
    line_color=hex_to_rgba(font_color),
)
fig_cumulative_net_orders.add_annotation(
    x='2018-10-01',
    y=0.8,
    xref='x',
    yref='paper',
    text='Lion Air accident: October 29, 2018',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    font=dict(size=22, color='black')
)


fig_cumulative_net_orders.add_vline(
    x='2019-03-01',
    line_width=2,
    line_dash='dash',
    line_color=hex_to_rgba(font_color),
)
fig_cumulative_net_orders.add_annotation(
    x='2019-03-01',
    y=0.8,
    xref='x',
    yref='paper',
    text='Ethiopian Airlines accident: March 10, 2019',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    font=dict(size=22, color='black')
)

fig_cumulative_net_orders.add_vline(
    x='2020-01-01',
    line_width=2,
    line_dash='dash',
    line_color=hex_to_rgba(font_color),
)
fig_cumulative_net_orders.add_annotation(
    x='2020-01-01',
    y=0.8,
    xref='x',
    yref='paper',
    text='COVID-19',
    textangle=-90,
    showarrow=False,
    xanchor='right',
    yanchor='middle',
    font=dict(size=22, color='black')
)


# #Overlay
# fig_cumulative_net_orders.add_shape(
#     type='rect',
#     x0='2018-01-01',
#     x1='2021-01-01',
#     y0=-250,
#     y1=8000,
#     xref='x',
#     yref='y',
#     fillcolor=hex_to_rgba(highlight_color, 0.2),
#     opacity=1,
#     line=dict(
#         color='orange',
#         width=0,
#         dash='dash'
#     ),
#     layer='above'
# )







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
        html.P('''Lorem ipsum dolor sit amet, consectetur adipiscing elit. Maecenas tempor leo in lobortis congue. Mauris vitae ipsum sed nisi aliquet lobortis et vitae ligula. Nunc vel lacus eget tortor placerat pulvinar. Praesent justo eros, viverra eu quam vitae, viverra venenatis sapien. Praesent dictum magna augue, nec semper quam tristique a. Sed tempus nec metus at consectetur. Pellentesque viverra, sem ac sollicitudin tempor, dui odio bibendum ante, quis imperdiet massa felis ut felis. Nulla commodo posuere feugiat. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Integer sodales neque vitae est placerat, eget facilisis lacus iaculis. Donec porta vestibulum libero vel convallis. Cras quis ligula quam. Praesent et sem lacus.
                Nullam non magna nisl. Sed vehicula feugiat ex, nec scelerisque velit ornare et. Vestibulum quam mi, mattis sit amet volutpat hendrerit, sagittis at arcu. Sed convallis interdum mollis. Curabitur tincidunt at metus ac bibendum. Donec a dui sit amet orci egestas sodales. Aliquam turpis metus, venenatis quis risus non, consequat facilisis neque. Suspendisse laoreet orci fermentum placerat lacinia. Nam commodo, erat sed eleifend vehicula, nulla libero ornare sapien, eget ornare felis tellus ac quam. Integer arcu ex, condimentum ut arcu ac, mollis fermentum odio. Sed dictum metus vel lacus efficitur, ac blandit mi malesuada. Nullam a nunc magna. Vivamus fermentum suscipit est. Curabitur tincidunt, odio ultrices condimentum varius, felis ligula pharetra dolor, sed porta nibh dolor ac urna.
            ''')
    ],
        style={'color':'#000000'},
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
        id='section_market_share'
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

@callback(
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




if __name__ == '__main__':
    app.run(debug=True, threaded=True)
