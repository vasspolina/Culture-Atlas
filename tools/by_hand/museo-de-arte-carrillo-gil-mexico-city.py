"""Museo de Arte Carrillo Gil, Avenida Revolucion 1608, San Angel, Mexico City (Augusto H. Alvarez and Enrique Carral
Icaza, designed 1958, opened 1974; the front was refaced in the 1980s: museum's room sheets and Chilango).

A plain closed box of large bush-hammered concrete panels, with one small projecting window on the avenue, standing over
a lowered forecourt; ramps inside climb under a long skylight. Photographs seen: the avenue side with the name wall and
the window box (My Art Guides), the south-west corner with the lettering (Flickr), the whole block from the south-west
at night, with the 2004 artwork "Paracaidista" hung on it (Wikimedia Commons; the artwork was temporary and is left
out), the skylight from inside (My Art Guides). Satellite: Esri World Imagery.

Plan: OpenStreetMap way 28932424, 31.5 by 25.8 m. From the satellite picture: the white skylight roof, the sunk
service roof north of it and the small stair and plant block that stands out at the north, beyond the mapped outline.
Estimated: the height, 14.5 m, worked out from the perspective of the night photograph (13.7 to 16 m) for a building
described as having three storeys; the skylight's rise; the height of the north block; the place of the window box.

`along` runs north (bearing 5) up the avenue front from the south-west corner; `out` runs east, into the block.
"""
H = 14.5


def draw(h):
    s = h.site(5, 19.3491686, -99.1904403)
    P = h.part
    N, E = 31.5, 25.7
    return {
        'o': [s.box(0, N, 0, E)],
        'p': [
            P(s.box(0, N, 0, 11), 0, H),                 # the avenue side
            P(s.box(0, 11.5, 11, E), 0, H),              # south-east
            P(s.box(11.5, N, 19.5, E), 0, H),            # east side
            P(s.box(11.5, 25.8, 11, 19.5), 0, H + 0.9),  # the skylight over the ramps
            P(s.box(25.8, N, 11, 19.5), 0, H - 2.5),     # the sunk service roof
            P(s.box(N, 37.5, 12.5, 18.5), 0, H - 1.5),   # stair and plant, outside the mapped outline
            P(s.box(3.3, 6.5, -0.9, 0), 3.9, 7.4),     # the window box on the avenue
        ],
        'v': 45,
        'g': [
            '###########',
            '###########',
            '###########',
            '#######..##',
            '#######..##',
            '###########',
            '###########',
            '.#########.',
        ],
    }
