"""Associacao Nucleo de Arte, Rua da Argelia 194, Polana Cimento, Maputo: a one-storey colonial villa (architect and
date of building not found) that the artists' association has used since its official foundation in 1948 and that a
group of young artists reopened in 1993.

The record's pin (-25.969, 32.573, rounded) is not the building: it lies in the Baixa about 2 km west-north-west. The
villa stands on the north side of Rua da Argelia, just east of its corner with Avenida Francisco Orlando Magumbwe, at
about -25.97763, 32.59076. OpenStreetMap maps it there as way 259040011, "Nucleo d'Arte" (amenity arts_centre,
addr:housenumber 194, Rua da Argelia), and the same building shows on the Esri satellite view as a red tiled hipped
roof, with the mapped outline about 3 m south of the roof as the imagery draws it (the shapes agree, so the mapped
position is kept).

Sources: the late-1990s profile on africaserver.nl (its front photograph from the street: one storey on a raised
plinth, a long front of tall paired windows with the entrance and name board in the middle, a low wall and railing
along the pavement; the text: an old villa with an extension, an adjoining terrace, a shed for the artists, garden
studios); the Esri World Imagery tiles at zoom 19 (main hipped roof, a lower wing at the east end, a blue covered
terrace in the angle south of that wing, a large tree over the ground further east); OpenStreetMap ways 259040011 and
259040012 (an adjoining one-level building east of the villa, now under the tree canopy). Published: one storey (the
photograph; building:levels 1 on the extension in OpenStreetMap). Estimated: all heights, from the photograph (window
heads about 3.5 m above the pavement, eaves about 4.8 m, a low hipped roof about 2.6 m high) and the roof slopes seen
from above; the plan sizes come from the mapped outline (main block 15.7 by 14.2 m, east wing 4.5 by 5.3 m, extension
about 22 by 9 m) and the terrace from the satellite view.

Frame: `along` runs east-south-east along the street front (bearing 107.9) from the villa's south-west corner;
`out` runs south-south-west toward Rua da Argelia (bearing 197.9), so the building lies at negative `out`, its street
front at out = 0.
"""

CORNER = (-25.9776585, 32.5906324)   # the south-west corner of the mapped outline
BEARING = 107.9

# OpenStreetMap way 259040011, the villa.
VILLA = [[32.5906758, -25.9775374], [32.5906324, -25.9776585], [32.5907071, -25.9776802], [32.5907818, -25.9777018],
         [32.5908091, -25.9776257], [32.5908516, -25.977638], [32.5908677, -25.977593], [32.5906758, -25.9775374]]
# OpenStreetMap way 259040012, the one-level extension to the east.
EXTENSION = [[32.5908677, -25.977593], [32.5910774, -25.9776601], [32.5910461, -25.9777373], [32.59084, -25.9776697],
             [32.5908516, -25.977638], [32.5908677, -25.977593]]


def draw(h):
    s = h.site(BEARING, *CORNER)
    part = h.part
    p = []

    # The villa's main block under its hipped tiled roof: the street front with the entrance, 15.7 m long.
    p.append(part(s.box(0, 15.7, -14.16, 0), 0, 7.4, 2.6, 'hipped'))
    # The plinth the front stands on, a step out from the wall, with the entrance steps in the middle.
    p.append(part(s.box(-0.3, 16.0, -0.3, 0.6), 0, 0.8))
    p.append(part(s.box(6.6, 9.1, 0.6, 1.6), 0, 0.4))
    # The lower wing at the east end, set back from the front, roofed lower than the main block.
    p.append(part(s.box(15.7, 20.17, -14.18, -8.91), 0, 6.3, 1.9, 'hipped'))

    # The extension (mapped, one level), here with a flat roof; it lies under a large tree on the aerial view.
    p.append(part(EXTENSION, 0, 3.4))

    # The covered terrace in the angle south of the east wing: a light roof on posts.
    a0, a1, o0, o1 = 15.7, 26.0, -8.9, -3.0
    p.append(part(s.box(a0, a1, o0, o1), 2.7, 3.0))
    for a, o in ((a1 - 0.3, o1 + 0.3), (a1 - 0.3, -5.7), (20.8, o1 + 0.3), (15.95, o1 + 0.3)):
        p.append(part(s.box(a - 0.12, a + 0.12, o - 0.12, o + 0.12), 0, 2.7))

    outline = [VILLA, EXTENSION]

    # Its mark: the street front, one storey under a low hipped roof, tall windows either side of the middle door,
    # on its plinth.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#####.#####',
            '###########']
    # Looking north-north-east from Rua da Argelia at the street front.
    return {'o': outline, 'p': p, 'v': 18, 'g': mark}
