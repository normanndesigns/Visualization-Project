bg_color = '#fff'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'
airbus_color = '#98a03e'
boeing_color = "#3e3584"
# airbus_color = '#1CACAC'
# boeing_color = "#C25236"
# airbus_color = '#0044C2'
# boeing_color = '#EF4DC7'
dot_color = '#98a03e'
# dot_color = '#EF4DC7'
# airbus_color = '#FF5722'
# boeing_color = '#0044C2'
font_family = 'LosingGrip'
font_color = '#2a3f5f'
highlight_color = '#3e3584'

def hex_to_rgba(hex_color, alpha=1.0):
    hex_color = hex_color.lstrip('#')

    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)

    return f'RGBA({r},{g},{b},{alpha})'
