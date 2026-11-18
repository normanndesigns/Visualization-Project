
# Import packages
from dash import Dash, html, dcc
import pandas as pd
import dash_ag_grid as dag
import plotly.express as px

bg_color = '#F2F0EF'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'
airbus_color = '#FF5722'
boeing_color = '#007BFF'


airbusData = pd.read_csv('./dataset/airbus_gross_orders.csv')
boeingData = pd.read_csv('./dataset/boeing_gross_orders.csv')


# Airbus
# Gross Orders
AirbusGrossOrders = airbusData.copy()
AirbusGrossOrders['Date'] = pd.to_datetime(
    AirbusGrossOrders['Month'],
    format='%b %Y'
)

AirbusGrossOrders = AirbusGrossOrders[['Date', 'Airbus A320 family gross orders']]
AirbusGrossOrders = AirbusGrossOrders.rename(
    columns={'Airbus A320 family gross orders': 'Orders'}
)
AirbusGrossOrders['Manufacturer'] = 'Airbus'

# Net Orders
AirbusNetOrders = airbusData.copy()
AirbusNetOrders['Date'] = pd.to_datetime(
    AirbusNetOrders['Month'],
    format='%b %Y'
)

AirbusNetOrders = AirbusNetOrders[
    ['Date', 'Total net orders', 'Cancellations']
]
AirbusNetOrders['Manufacturer'] = 'Airbus'

# Boeing
# Gross Orders
BoeingGrossOrders = boeingData.copy()
BoeingGrossOrders['Date'] = pd.to_datetime(
    BoeingGrossOrders['Month'],
    format='%b %Y'
)
BoeingGrossOrders = BoeingGrossOrders[['Date', 'Boeing 737 family gross orders']]
BoeingGrossOrders = BoeingGrossOrders.rename(
    columns={'Boeing 737 family gross orders': 'Orders'}
)
BoeingGrossOrders['Manufacturer'] = 'Boeing'

# Net Orders
BoeingNetOrders = boeingData.copy()
BoeingNetOrders['Date'] = pd.to_datetime(
    BoeingNetOrders['Month'],
    format='%b %Y'
)

BoeingNetOrders = BoeingNetOrders[
    ['Date', 'Total net orders', 'Cancellations']
]
BoeingNetOrders['Manufacturer'] = 'Boeing'


# Orders
orders = pd.concat([AirbusGrossOrders, BoeingGrossOrders], ignore_index=True)
orders = orders.sort_values('Date')
orders = orders.loc[(orders['Date'] >= '2015-01-01') & (orders['Date'] < '2025-01-01')]

fig_orders = px.line(
    orders,
    x='Date',
    y='Orders',
    color='Manufacturer',
    title='Monthly Gross Aircraft Orders: Airbus vs Boeing',
    labels={
        'Date': 'Timeline',
        'Orders': 'Number of Orders',
        'Manufacturer': 'Manufacturer'
    },
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    }
)

fig_orders.update_layout(
    template='plotly_white',
    hovermode='x unified',
    xaxis_title='Timeline',
    yaxis_title='Number of Orders',
    legend_title='Manufacturer',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
)

fig_orders.update_xaxes(
    tickformatstops=[
        dict(dtickrange=[None, "M1"], value="%b %Y"),
        dict(dtickrange=["M1", "M12"], value="%b %Y"),
        dict(dtickrange=["M12", None], value="%Y")
    ],
    # Timeline slider at the bottom?
    rangeslider_visible=True
)
fig_orders.update_layout(font=dict(family='dpdorkdiary'))

# Cancellations
netOrders  = pd.concat([AirbusNetOrders, BoeingNetOrders], ignore_index=True)
netOrders  = netOrders .sort_values('Date')
netOrders  = netOrders .loc[(netOrders ['Date'] >= '2015-01-01') & (netOrders ['Date'] < '2025-01-01')]

fig_net_orders = px.line(
    netOrders,
    x='Date',
    y='Total net orders',
    color='Manufacturer',
    custom_data=['Cancellations'],
    title='Monthly net orders: Airbus vs Boeing',
    labels={
        'Date': 'Timeline',
        'Total net orders': 'Number of Net Orders',
        'Manufacturer': 'Manufacturer'
    },
    color_discrete_map={
        'Airbus': airbus_color,
        'Boeing': boeing_color
    }
)

# Custom hover information
fig_net_orders.update_traces(
    hovertemplate=
    '<b>%{fullData.name}</b><br>' +
    'Date: %{x|%b %Y}<br>' +
    'Net Orders: %{y:,.0f}<br>' +
    'Cancellations: %{customdata[0]:,.0f}' +
    '<extra></extra>'
)

fig_net_orders.update_layout(
    template='plotly_white',
    hovermode='x unified',
    xaxis_title='Timeline',
    yaxis_title='Number of Net Orders',
    legend_title='Manufacturer',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
    font=dict(family='dpdorkdiary')
)

fig_net_orders.update_xaxes(
    tickformatstops=[
        dict(dtickrange=[None, "M1"], value="%b %Y"),
        dict(dtickrange=["M1", "M12"], value="%b %Y"),
        dict(dtickrange=["M12", None], value="%Y")
    ],
    # rangeslider_visible=True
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
        #Airbus vs Boeing orders chart
        dcc.Graph(
            id='Gross_Aircraft_Order',
            figure=fig_orders,
            config={
                    'displayModeBar': False
            },
            style={'width': '90%', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_gross_orders'
    ),
    html.Section([
        #Airbus vs Boeing cancellations
        dcc.Graph(
            id='Cancellations',
            figure=fig_net_orders,
            config={
                    'displayModeBar': False
            },
            style={'width': '90%', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_cancellations'
    ),
    # Scroll navigation
    html.Nav([
        # Up arrow
        html.Button(
            html.Img(src='assets/up_arrow.svg'),
                id="scroll-up",
                className="scroll-arrow",
                title="Previous section"
            ),

            # Automatically generated dots
            html.Div(id="scroll-dots", className="scroll-dots"),

            # Down arrow
            html.Button(
                html.Img(src='assets/down_arrow.svg'),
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



if __name__ == '__main__':
    app.run(debug=True, threaded=True)
