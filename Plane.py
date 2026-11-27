
# Import packages
from dash import Dash, dcc, html, Input, Output, callback, no_update, State, ctx
import copy
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from Spike_data import spike_dates
import plotly.graph_objects as go
from Spike_data import spike_dates

bg_color = '#F2F0EF'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'
airbus_color = '#FF5722'
boeing_color = '#007BFF'
font_family = 'LosingGrip'
font_color = '#2a3f5f'
font_family = 'LosingGrip'
font_color = '#2a3f5f'


airbusData = pd.read_csv('./dataset/airbus_gross_orders.csv')
boeingData = pd.read_csv('./dataset/boeing_gross_orders.csv')


# Net Orders
AirbusNetOrders = airbusData
AirbusNetOrders = airbusData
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
BoeingNetOrders = boeingData
BoeingNetOrders['Date'] = pd.to_datetime(
    BoeingNetOrders['Month'],
    format='%b %Y'
)

BoeingNetOrders = BoeingNetOrders[
    ['Date', 'Total net orders', 'Cancellations']
]
BoeingNetOrders['Manufacturer'] = 'Boeing'

# Cancellations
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
# Cancellations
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
fig_net_orders = px.line(
    netOrders,
    x='Date',
    y='Total net orders',
    y='Total net orders',
    color='Manufacturer',
    title='Monthly net orders: Airbus vs Boeing',
    title='Monthly net orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    }
)

# Custom hover information
fig_net_orders.update_layout(
# Custom hover information
fig_net_orders.update_layout(
    template='plotly_white',
    xaxis_title='Timeline',
    yaxis_title='Number of Net Orders',
    hovermode='closest',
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
        # bordercolor='grey'
    )
)

fig_net_orders.update_xaxes(
    dtick='M12',
    tickformat='%Y',
    ticklabelmode='period'
    # rangeslider_visible=True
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





# Cummulative Net Orders
netOrders['Cumulative Net Orders'] = (
    netOrders.groupby('Manufacturer')['Total net orders']
    .cumsum()
)

fig_cumulative_net_orders = px.line(
    netOrders,
    x='Date',
    y='Cumulative Net Orders',
    y='Cumulative Net Orders',
    color='Manufacturer',
    title='Cumulative Net Aircraft Orders: Airbus vs Boeing',
    title='Cumulative Net Aircraft Orders: Airbus vs Boeing',
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    },
    },
)

fig_cumulative_net_orders.update_layout(
fig_cumulative_net_orders.update_layout(
    template='plotly_white',
    hovermode="x unified",
    hovermode="x unified",
    xaxis_title='Timeline',
    yaxis_title='Cumulative Net Orders',
    yaxis_title='Cumulative Net Orders',
    legend_title='Manufacturer',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
    title_font=dict(size=24),
    font=dict(family=font_family, size=16)
    title_font=dict(size=24),
    font=dict(family=font_family, size=16)
)

fig_cumulative_net_orders.update_xaxes(
fig_cumulative_net_orders.update_xaxes(
    tickformatstops=[
        dict(dtickrange=[None, "M1"], value="%b %Y"),
        dict(dtickrange=["M1", "M12"], value="%b %Y"),
        dict(dtickrange=["M12", None], value="%Y")
    ],
    # rangeslider_visible=True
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

fig_cumulative_net_orders.update_traces(
    mode="lines", 
    customdata=netOrders[['Cancellations']].values,
    hovertemplate=
    '<b>%{fullData.name}</b><br>' +
    'Cumulative Net Orders: %{y:,.0f}<br>' +
    'Monthly Cancellations: %{customdata[0]:,.0f}' +
    '<extra></extra>'
)

app = Dash()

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
        #Airbus vs Boeing net orders
        dcc.Graph(
            id='Net_Order',
            figure=fig_net_orders,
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
        id='section_net_orders',
        style={
            'position': 'relative'
        }
    ),

    html.Section([
        #Airbus vs Boeing cummulative net order
        #Airbus vs Boeing cummulative net order
        dcc.Graph(
            id='Cummulative_net_order',
            figure=fig_cumulative_net_orders,
            id='Cummulative_net_order',
            figure=fig_cumulative_net_orders,
            config={
                    'displayModeBar': False
            },
            style={'width': '100vw', 'height': '100vh'}
            style={'width': '100vw', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_cancellations'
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
