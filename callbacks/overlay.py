from dash import Input, Output, State

def callbacks(app):
    app.clientside_callback(
        """
        function(restyle_net, restyle_cumulative, figure_net, figure_cumulative) {
            const ctx = dash_clientside.callback_context;
            const triggeredId = ctx.triggered_id;
            const no_update = dash_clientside.no_update;

            let restyle_data;
            let figure;
            let annotationMap;
            let shapeMap;

            if (triggeredId === 'Net_Order') {
                annotationMap = {
                    4: 'lion',
                    5: 'ethiopian',
                    6: 'covid',
                    7: 'overlay_net',
                    8: 'overlay_covid'
                };

                shapeMap = {
                    7: 0,
                    8: 1
                };

                restyle_data = restyle_net;
                figure = figure_net;

            } else if (triggeredId === 'Cummulative_net_order') {
                annotationMap = {
                    2: 'lion',
                    3: 'ethiopian',
                    4: 'covid',
                    5: 'overlay_cum',
                    6: 'overlay_covid'
                };

                shapeMap = {
                    5: 0,
                    6: 1
                };

                restyle_data = restyle_cumulative;
                figure = figure_cumulative;

            } else {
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

                // Update the corresponding annotation
                newFigure.layout.annotations.forEach(annotation => {
                    if (annotation.name === annotationName) {
                        annotation.visible = isVisible;
                    }
                });

                // Update the corresponding shape
                const shapeIndex = shapeMap[traceIndex];

                if (shapeIndex !== undefined &&
                    newFigure.layout.shapes[shapeIndex]) {
                    newFigure.layout.shapes[shapeIndex].visible = isVisible;
                }
            });

            if (triggeredId === 'Net_Order') {
                return [newFigure, no_update];
            }

            return [no_update, newFigure];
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