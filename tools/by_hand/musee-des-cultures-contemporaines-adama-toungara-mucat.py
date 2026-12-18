"""Musée des Cultures Contemporaines Adama Toungara (MuCAT), Rond-point de la Mairie, Abobo, Abidjan.

Designed by Issa Diabaté (Koffi & Diabaté Architectes) and opened on 11 March 2020, opposite Abobo town hall. Press
reports give the plot as 3,500 m², a main exhibition hall of 400 m² and a small one of 120 m², a 65-seat conference
room, a library and media library, offices, workshops, stores and parking. No plan or height has been published.

OpenStreetMap maps the walled plot (way 1208276719, tagged with the museum's name, 3,490 m²). Inside it, it has only
a 19 x 47 m block (way 1208276720) and a small square, and the block sits about 5 m east of where the imagery shows the
building. The walled plot itself lines up with the imagery to within about 2 m, so this plan is measured off Esri
World Imagery (zoom 19, about 0.30 m a pixel), and the mapped outlines are not used.

The aerial view shows a dark flat roof in three main pieces: a long top-lit hall (19 x 50 m, six rows of three square
skylights; the mapped block is the same size), a block at the north tip of the plot whose east side follows the curve
of the street (two rows of three skylights), and a narrow single-storey strip along the west wall (a column of
skylights) joining the two. An open court with a tree lies between the north block and the hall, on the street side.
A lower roofed strip runs along the hall's east side, probably the covered way and parking.
Photographs I saw: the street entrance (a plain dark plum-coloured wall with a flat top, the name on a sign band, a wide
recessed doorway and a gate beside it), the entrance hall, the covered passage beside a glass wall, the library, and
the main gallery (bare concrete ceiling with square light wells). Heights are my estimates from those photographs:
the entrance wall about 7 m (people beside the doorway), the hall about 7 m (gallery ceiling about 5.5 m), the
strips 4 to 4.5 m. Plan sizes are good to about 1 m; heights to about 1.5 m. I could not tell for sure which face
carries the entrance; the north block's street side (east) is the likeliest.

Frame: `along` runs north from the pin, `out` east, towards the roundabout. Positions are read off the imagery in its
pixels (P below) and turned into metres. The pin stands on the hall's north end.
"""
import math

# Esri World Imagery, zoom 19: pixel (x, y) of a 4 x 3 tile mosaic starting at tile (256290, 254237).
_Z, _TX, _TY = 2 ** 19, 256290, 254237


def _lonlat(x, y):
    lon = (_TX + x / 256) / _Z * 360 - 180
    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (_TY + y / 256) / _Z))))
    return [lon, lat]


def draw(h):
    s = h.site(0)
    part = h.part

    def P(x, y):
        return s.of(_lonlat(x, y))

    def ring(*pts):
        return s.ring([P(x, y) for x, y in pts])

    def box(x0, y0, x1, y1):
        return ring((x0, y0), (x1, y0), (x1, y1), (x0, y1))

    def sky(x, y, base, r=2.5):
        return part(box(x - r, y - r, x + r, y + r), base, base + 0.7)

    north = ((334, 193), (389, 193), (402, 262), (334, 262))
    parts = [
        # the north block on the street: entrance, offices, library, conference room
        part(ring(*north), 0, 7.5),
        # the single-storey strip along the west wall, from the north block to the south end
        part(box(334, 262, 352, 470), 0, 4.5),
        # the top-lit exhibition hall
        part(box(352, 300, 417, 469), 0, 7.0),
        # the lower roofed strip along the hall's east side
        part(box(417, 318, 437, 472), 0, 4.0),
    ]
    # skylights: six rows of three on the hall, two rows of three on the north block, a column on the west strip
    parts += [sky(x, y, 7.0) for y in (335, 354, 374, 395, 416, 437) for x in (365, 385, 405)]
    parts += [sky(x, y, 7.5, 2.0) for y in (215, 233) for x in (364, 380, 392)]
    parts += [sky(343, y, 4.5, 2.0) for y in (272, 291, 375, 396, 418)]

    o = [ring((334, 193), (389, 193), (402, 262), (352, 262), (352, 300), (417, 300), (417, 318), (437, 318),
              (437, 472), (334, 472))]
    g = [
        '###########',
        '#.........#',
        '###########',
        '###########',
        '###########',
        '#......####',
        '#......####',
        '#......#.#.',
        '#......#.#.',
        '#......#.#.',
    ]
    return {'o': o, 'p': parts, 'v': 235, 'g': g}
