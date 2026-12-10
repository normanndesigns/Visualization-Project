
from dash import Dash, html

import utils.colors as colors
from layout import (
    net_orders,
    cumulative_net_orders,
    market_shares,
)
from callbacks import (
    infobox as infobox_callbacks,
    overlay as overlay_callbacks,
    utils as utils_callbacks
)

app = Dash(__name__)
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
            --bg_color: {colors.bg_color};
            --grid_color: {colors.grid_color};
            --graph_border_color: {colors.graph_border_color};
            --airbus_color: {colors.airbus_color};
            --boeing_color: {colors.boeing_color};
            --font_family: {colors.font_family};
            --font_color: {colors.font_color};
            --highlight_color: {colors.highlight_color};
            --dot_color: {colors.dot_color};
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
            html.A(html.Img(src="/assets/images/cbsnews.png"), href="https://www.wcbi.com/boeing-posts-first-annual-loss-since-1997-on-737-max-costs/", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/abcnews.png"), href="https://latency.ingest.abcnews.com/US/boeing-737-max-crash-victims-families-fear-aircraft/story?id=74321546", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/spiegel.png"), href="https://www.spiegel.de/international/business/737-max-boeing-s-crashes-expose-systemic-failings-a-1282869.html", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/bbcnews1.png"), href="https://www.bbc.com/news/business-55582496?web=1", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/theguardian.png"), href="https://www.theguardian.com/business/2020/mar/06/boeing-culture-concealment-fatal-737-max-crashes-report", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/theguardian2.png"), href="https://www.theguardian.com/business/2020/jan/09/boeing-737-max-internal-messages", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/washingtonpost.png"), href="https://www.washingtonpost.com/local/trafficandcommuting/boeing-737-max-crashes-were-horrific-culmination-of-errors-investigators-say/2020/09/16/72e5d226-f761-11ea-89e3-4b9efa36dc64_story.html", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/washingtonpost.png"), href="https://www.washingtonpost.com/local/trafficandcommuting/boeing-737-max-crashes-were-horrific-culmination-of-errors-investigators-say/2020/09/16/72e5d226-f761-11ea-89e3-4b9efa36dc64_story.html", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/washingtonpost.png"), href="https://www.washingtonpost.com/local/trafficandcommuting/boeing-737-max-crashes-were-horrific-culmination-of-errors-investigators-say/2020/09/16/72e5d226-f761-11ea-89e3-4b9efa36dc64_story.html", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/washingtonpost.png"), href="https://www.washingtonpost.com/local/trafficandcommuting/boeing-737-max-crashes-were-horrific-culmination-of-errors-investigators-say/2020/09/16/72e5d226-f761-11ea-89e3-4b9efa36dc64_story.html", target="_blank", className='headline'),
            html.A(html.Img(src="/assets/images/washingtonpost.png"), href="https://www.washingtonpost.com/local/trafficandcommuting/boeing-737-max-crashes-were-horrific-culmination-of-errors-investigators-say/2020/09/16/72e5d226-f761-11ea-89e3-4b9efa36dc64_story.html", target="_blank", className='headline'),
            html.Div([
                html.P('''"If it's Boeing, I'm not going" - Did the 737 MAX crashes change who airlines trust?'''),
                html.P('''Before you book your next flight, do you check which aircraft you will be flying on? After 
                          two 737 MAX crashes, many passengers started to. This project asks whether airlines
                          reacted the same way.''')
            ],
            className='headlines_center')
        ],
            id='section_headlines',
            className='section'
    ),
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
        html.P('''Now the story is yours to explore. The chart below shows the monthly net orders of the Airbus A320 family and the Boeing 737 family, which means new orders minus cancellations. When a line drops below zero, more aircraft were cancelled than ordered in that month. Some months stand out because of large orders, air shows or end-of-year deals. These can cause sudden peaks and drops, so not every change is related to the 737 MAX crisis. Click on the dots to find out what happened in these months. Take a closer look at 2019 and 2020: how did airlines react to the grounding of the 737 MAX, and how did Airbus do in the same period?'''),
        html.P('''Ready for takeoff? ''', className="takeoff"),
        html.Img(src="/assets/control_tower.svg", className="control_tower"),
        html.Img(src="/assets/plane_flying.svg", className="plane_flying"),
        html.Img(src="/assets/ticket.svg", className="ticket")
    ],
        id='section_text_between_plane_an_graph',
        className='section'
    ),
    net_orders.layout(),
    cumulative_net_orders.layout(),
    market_shares.layout(),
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

infobox_callbacks.callbacks(app)
overlay_callbacks.callbacks(app)
utils_callbacks.callbacks(app)

if __name__ == '__main__':
    app.run(
        host="localhost",
        port=8050,
        debug=True,
        threaded=True
    )