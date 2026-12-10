bg_color = '#F2F0EF'
grid_color = '#EAE5E4'
graph_border_color = '#AFAFAF'
airbus_color = '#288046'
boeing_color = "#7C3D09"
# airbus_color = '#0044C2'
# boeing_color = '#EF4DC7'
dot_color = '#288046'
# dot_color = '#EF4DC7'
# airbus_color = '#FF5722'
# boeing_color = '#0044C2'
font_family = 'LosingGrip'
font_color = '#2a3f5f'
highlight_color = '#cd00ff'

def hex_to_rgba(hex_color, alpha=1.0):
    hex_color = hex_color.lstrip('#')

    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)

    return f'RGBA({r},{g},{b},{alpha})'
