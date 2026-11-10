
# Import packages
from dash import Dash, html, dcc
import pandas as pd
import dash_ag_grid as dag
import plotly.express as px

bg_color = '#F2F0EF'

airbusData = pd.read_csv('./dataset/airbus_gross_orders.csv')
boeingData = pd.read_csv('./dataset/boeing_gross_orders.csv', sep='\t')


# Airbus
airbusData['Date'] = pd.to_datetime(
    airbusData['Month'],
    format='%b %Y'
)
airbusData = airbusData[['Date', 'Airbus A320 family gross orders']]
airbusData = airbusData.rename(
    columns={'Airbus A320 family gross orders': 'Orders'}
)
airbusData['Manufacturer'] = 'Airbus'


# Boeing
boeingData['Date'] = pd.to_datetime(
    boeingData['Order Month'].astype(str) + '-' + boeingData['Order Year'].astype(str),
    format='%b-%Y'
)
boeingData = (boeingData.groupby('Date', as_index=False)['Quantity'].sum())
boeingData = boeingData.groupby("Date")["Quantity"].sum().reset_index()
boeingData = boeingData.rename(columns={"Quantity": "Orders"})
boeingData['Manufacturer'] = 'Boeing'


# Orders
orders = pd.concat(
    [airbusData, boeingData],
    ignore_index=True
)
orders = orders.sort_values('Date')

orders = orders.loc[
    (orders['Date'] >= '2015-01-01') & (orders['Date'] < '2026-01-01')
]


fig = px.line(
    orders,
    x='Date',
    y='Orders',
    color='Manufacturer',
    markers=True,
    title='Monthly Gross Aircraft Orders: Airbus vs Boeing',
    labels={
        'Date': 'Timeline',
        'Orders': 'Number of Orders',
        'Manufacturer': 'Manufacturer'
    },
    color_discrete_map={
        'Airbus': '#E63946',
        'Boeing': '#2563EB'
    }
)

fig.update_layout(
    template='plotly_white',
    hovermode='x unified',
    xaxis_title='Timeline',
    yaxis_title='Number of Orders',
    legend_title='Manufacturer',
    paper_bgcolor=bg_color,
    plot_bgcolor=bg_color,
)

fig.update_xaxes(
    tickformatstops=[
        dict(dtickrange=[None, "M1"], value="%b %Y"),
        dict(dtickrange=["M1", "M12"], value="%b %Y"),
        dict(dtickrange=["M12", None], value="%Y")
    ],
    # Timeline slider at the bottom?
    rangeslider_visible=True
)


app = Dash()

app.layout = html.Div([
    html.Section([
        html.H1('Boeing 737 Max Crisis')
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
        dcc.Graph(
            id='Gross_Aircraft_Order',
            figure=fig,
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
