"""Museo del Humor, Calle 60 at the corner of Calle 45, San Antonio de los Baños (house of the Marqués de Campo Florido,
1830; museum since 1979, restored then; local monument 1980).

Sources: EcuRed ("Museo del Humor": stone and hardwood house, Spanish-tile roofs, an inner courtyard); a photograph of the
Calle 60 front looking north (viajescuba.org): one tall storey, two grilled windows and the studded door, a row of tiles
at the eave, the house ending in a corner pilaster with a lower garden wall running on; a photograph of the courtyard
(same page): a tiled gallery on wooden posts round a patio with a tree; Esri satellite imagery (zoom 18): a tiled U of
ranges round a small patio that opens north onto a walled garden. OpenStreetMap maps the house as one plain block,
31 m along Calle 45 and 12 m deep (way 1115725905); its south and east sides are kept here, the depth taken from the
imagery. No dimensions are published: the plan (34 m by 14 to 16 m) is measured from the imagery and the mapped block;
the 5.5 m eave and the roof rises are estimated from the photograph (the door and windows against the wall).

`along` runs west along Calle 45 from the corner with Calle 60 (the house's southeast corner); `out` runs north, away
from Calle 45, so Calle 60 lies at along = 0.
"""


def draw(h):
    s = h.site(274, 22.888238, -82.503841)
    part = h.part
    eave = 5.5
    p = []
    # The wing on Calle 60, with the entrance: its roof slopes to both streets at the corner.
    p.append(part(s.box(0, 9, 0, 14), 0, eave + 2.4, 2.4, 'hipped'))
    # The front range on Calle 45, between the two wings, its ridge along the street.
    p.append(part(s.box(9, 21, 0, 8.3), 0, eave + 2.2, 2.2, 'gabled'))
    # The west range, roofed over the whole depth.
    p.append(part(s.box(21, 34, 0, 16), 0, eave + 2.8, 2.8, 'hipped'))
    # The patio's gallery on wooden posts: lean-to roofs along the front range and the Calle 60 wing.
    p.append(part(s.box(9, 21, 8.3, 10.3), 0, 3.8, 0.6, 'skillion'))
    p.append(part(s.box(9, 11, 10.3, 14), 0, 3.8, 0.6, 'skillion'))
    o = s.ring([(0, 0), (34, 0), (34, 16), (21, 16), (21, 10.3), (11, 10.3), (11, 14), (0, 14)])
    # Its mark: the one-storey front under its tile eave, two tall grilled windows and the big door.
    mark = ['...........',
            '.#########.',
            '###########',
            '###########',
            '#..#..##..#',
            '#..#..##..#',
            '#..#..##..#',
            '#..#..##..#',
            '###########']
    # Seen from the corner, looking west-northwest: the Calle 60 front with the door, and the long side on Calle 45.
    return {'o': [o], 'p': p, 'v': 300, 'g': mark}
