"""Paekho (White Tiger) Art Studio, Sanwon Street, Taedonggang District, Pyongyang (architect and date not published).

The record is an organisation, the studio of the Korean People's Army that Korea Paekho Trading Corporation works
from. It has a building of its own: OpenStreetMap maps it as way 188867127, named "Korean People's Army Creation
(Baekho)", four storeys, on the north side of Sanwon Street across from the Iranian Embassy, as Koryo Tours places
the studio. Drawn: that one slab, a long four-storey block under a low hipped roof, with a one-storey porch on its
street front.

Sources. OpenStreetMap: the footprint (a rectangle about 78 by 16 m) and the four storeys. Esri World Imagery: the
rust-red hipped roof, the porch on the south front, the row of trees between the building and the street. Koryo
Studio photograph of the street front: pale stone-clad walls with blue windows between piers, a tall glazed bay
carrying the white tiger emblem, a mural wall along the street before it. Only part of that front shows, and the
glazed bay's place along it could not be fixed, so it is not drawn. Nothing is published: the wall height (four
storeys of about 4 m), the roof's rise and the porch are estimates from the photograph and the aerial view.

The record's pin (39.037, 125.785) sits on the building. `along` runs east-south-east with the street front from its
west corner; `out` runs south-south-west, towards the street, so the front is at out = 0, the block at out < 0,
the porch at out > 0.
"""
import math

SW = [125.7844454, 39.0372356]
SE = [125.7853263, 39.0370912]
NE = [125.7853641, 39.0372304]
NW = [125.7844833, 39.0373748]


def draw(h):
    k = math.cos(math.radians(SW[1])) * 111320
    bearing = math.degrees(math.atan2((SE[0] - SW[0]) * k, (SE[1] - SW[1]) * 111320)) % 360
    s = h.site(bearing, SW[1], SW[0])
    part = h.part

    a_e, _ = s.of(SE)
    _, depth = s.of(NW)
    slab = s.box(0, a_e, 0, depth)
    porch = s.box(22.0, 34.0, -0.5, 6.0)

    p = [
        part(slab, 0, 19.0, 3.0, 'hipped'),     # four storeys and the low hipped roof
        part(porch, 0, 4.5),                     # the porch on the street front
    ]
    g = [
        '...........',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '#####.#####',
        '####...####',
        '###########',
    ]
    return {'o': [slab, porch], 'p': p, 'v': round((bearing - 90) % 360), 'g': g}
