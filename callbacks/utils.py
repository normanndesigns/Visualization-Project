from dash import Input, Output

def callbacks(app):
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