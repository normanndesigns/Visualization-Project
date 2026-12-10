from dash import Input, Output, State, no_update, ctx, html
from utils import spike_data
import pandas as pd

def callbacks(app):
    @app.callback(
        Output('net-order-info', 'children'),
        Output('net-order-info', 'style'),
        Input('Net_Order', 'clickData'),
        Input('infobox-close', 'n_clicks', allow_optional=True),
        State('graph_size', 'data'),
        prevent_initial_call=True
    )
    def display_click_data(clickData, close_click, graph_size):
        if ctx.triggered_id == 'infobox-close':
            return None, {'display': 'none'}

        if not clickData or not graph_size:
            return no_update, no_update

        point = clickData['points'][0]

        formatted_date = pd.to_datetime(point['x']).strftime('%b %Y')
        manufacturer = "None"
        if(point['curveNumber'] == 2 or point['curveNumber'] == 0):
            manufacturer = 'Airbus'
        elif(point['curveNumber'] == 3 or point['curveNumber'] == 1):
            manufacturer = 'Boeing'

        if manufacturer == "None" or formatted_date not in spike_data.spike_dates[manufacturer]:
            return no_update, no_update

        info_box = html.Div([
            html.P(
                f"{formatted_date}",
                style={'marginTop': '0'},
                className='infobox-title'
            ),
            html.Hr(
                style={'marginBottom': '5px'},
                className='infobox-dash'
            ),
            html.P([
                f"{spike_data.spike_dates[manufacturer][formatted_date]['Event']}"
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
            href=spike_data.spike_dates[manufacturer][formatted_date]['Source'],
            style={
                'fontSize': '0.4em'
            },
            className='infobox-link'
            ),
            html.Button(
                "",
                id="infobox-close",
                n_clicks=0,
            )
        ],

        )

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