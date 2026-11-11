
# Import packages
from dash import Dash, html, dcc
import pandas as pd
import dash_ag_grid as dag
import plotly.express as px

bg_color = '#F2F0EF'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'

# airbusData = pd.read_csv('./dataset/airbus_gross_orders.csv')
# boeingData = pd.read_csv('./dataset/boeing_gross_orders.csv', sep='\t')


# # Airbus
# airbusData['Date'] = pd.to_datetime(
#     airbusData['Month'],
#     format='%b %Y'
# )
# airbusData = airbusData[['Date', 'Airbus A320 family gross orders']]
# airbusData = airbusData.rename(
#     columns={'Airbus A320 family gross orders': 'Orders'}
# )
# airbusData['Manufacturer'] = 'Airbus'


# # Boeing
# boeingData['Date'] = pd.to_datetime(
#     boeingData['Order Month'].astype(str) + '-' + boeingData['Order Year'].astype(str),
#     format='%b-%Y'
# )
# boeingData = (boeingData.groupby('Date', as_index=False)['Quantity'].sum())
# boeingData = boeingData.groupby("Date")["Quantity"].sum().reset_index()
# boeingData = boeingData.rename(columns={"Quantity": "Orders"})
# boeingData['Manufacturer'] = 'Boeing'


# # Orders
# orders = pd.concat(
#     [airbusData, boeingData],
#     ignore_index=True
# )
# orders = orders.sort_values('Date')

# orders = orders.loc[
#     (orders['Date'] >= '2015-01-01') & (orders['Date'] < '2026-01-01')
# ]


# fig = px.line(
#     orders,
#     x='Date',
#     y='Orders',
#     color='Manufacturer',
#     title='Monthly Gross Aircraft Orders: Airbus vs Boeing',
#     labels={
#         'Date': 'Timeline',
#         'Orders': 'Number of Orders',
#         'Manufacturer': 'Manufacturer'
#     },
#     color_discrete_map={
#         'Airbus': '#E63946',
#         'Boeing': '#2563EB'
#     }
# )

# fig.update_layout(
#     template='plotly_white',
#     hovermode='x unified',
#     xaxis_title='Timeline',
#     yaxis_title='Number of Orders',
#     legend_title='Manufacturer',
#     paper_bgcolor=bg_color,
#     plot_bgcolor=bg_color,
# )

# fig.update_xaxes(
#     tickformatstops=[
#         dict(dtickrange=[None, "M1"], value="%b %Y"),
#         dict(dtickrange=["M1", "M12"], value="%b %Y"),
#         dict(dtickrange=["M12", None], value="%Y")
#     ],
#     # Timeline slider at the bottom?
#     rangeslider_visible=True
# )

# Load dataset
df = pd.read_csv("./dataset/fleet_orders.csv")

# Clean column names
# df.columns = df.columns.str.strip()

# Ensure year and orders are numeric
# df["year"] = pd.to_numeric(df["year"], errors="coerce")
# df["orders_net"] = pd.to_numeric(df["orders_net"], errors="coerce")

# Filter Airbus A320 and Boeing 737
filtered = df[
    (
        (df["manufacturer"] == "Airbus") &
        (df["aircraft_family"] == "A320 family")
    ) |
    (
        (df["manufacturer"] == "Boeing") &
        (df["aircraft_family"] == "737")
    )
].copy()

# Aggregate annual net orders
plot_data = (
    filtered
    .groupby(["year", "manufacturer"], as_index=False)
    ["orders_net"]
    .sum()
)

# Create Plotly figure
annualNetOrders = px.line(
    plot_data,
    x="year",
    y="orders_net",
    color="manufacturer",
    markers=True,
    labels={
        "year": "Year",
        "orders_net": "Net Orders",
        "manufacturer": "Manufacturer"
    },
    color_discrete_map={
        "Airbus": "#FF8000",
        "Boeing": "#005A9C"
    },
    title="Annual Net Orders: Airbus A320 vs Boeing 737"
)

annualNetOrders.update_layout(
    template="plotly_white",
    hovermode="x unified",
    legend_title="Manufacturer",
    xaxis=dict(
        title="Year",
        dtick=1
    ),
    yaxis=dict(
        title="Net Orders",
        rangemode="tozero"
    ),
    margin=dict(l=60, r=40, t=80, b=60),
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color
)

annualNetOrders.update_xaxes(showline=True, linewidth=2, linecolor=graph_border_color, gridcolor=grid_color)
annualNetOrders.update_yaxes(showline=True, linewidth=2, linecolor=graph_border_color, gridcolor=grid_color)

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
        # Airbus vs Boeing orders chart
        # dcc.Graph(
        #     id='Gross_Aircraft_Order',
        #     figure=fig,
        #     config={
        #             'displayModeBar': False
        #     },
        #     style={'width': '90%', 'height': '100vh'}
        # )
        dcc.Graph(
            id="orders-line-chart",
            figure=annualNetOrders,
            config={
                    'displayModeBar': False
            },
            style={'width': '90%', 'height': '100vh'}
        )
    ],
        className='section',
        id='section_gross_orders'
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
