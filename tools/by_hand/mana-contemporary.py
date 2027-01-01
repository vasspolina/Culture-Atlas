"""Mana Contemporary, 888 Newark Avenue, Jersey City, New Jersey.

The arts centre has filled the former Lorillard tobacco works since 2011: two parallel six-storey brick wings joined by a
tall link, a four-storey block with a slanting front towards the lawn on Newark Avenue, and the low former power house
with arched windows on the north side. Between the power house and the four-storey block a flight of steps climbs to
the single-storey entrance building, with a court behind it between the two tall wings.

Sources: OpenStreetMap way 410130143 (named for the centre) for the wall lines; the Esri aerial for which parts are
high and low and for the court (the tall roofs lean on it, so the lines are the map's); photographs of the entrance
steps and of the whole works from the west (manacontemporary.com, jerseydigs.com, manacommon.com, Alamy).
Heights are read from the photographs by storeys, none is published: tall wings and link 26 (six storeys), block on
the lawn 16.5 (four storeys), power house 11, entrance building 5.5 (against a person at the door).
Estimated: where the entrance building ends and the court begins (8 m west of the pin), and the width of the link.
Left out: the brick smokestack at the power house's south-west corner, the water tank on the link, the east court's
small stair tower.

`along` runs east-south-east (bearing 111), from the entrance steps into the works; `out` runs towards Newark Avenue.
"""


def draw(h):
    s = h.site(111, 40.736943, -74.068626)
    p = []

    def box(a0, a1, o0, o1, top):
        p.append(h.part(s.box(a0, a1, o0, o1), 0, top))

    # the two tall wings and the link between them
    box(-22.8, 54.5, -36.5, -4.6, 26)
    box(-22.5, 54.8, 13.6, 45.8, 26)
    box(24.3, 32, -4.6, 13.6, 26)
    # four-storey block with the slanting front
    p.append(h.part(s.ring([(-64.2, 11.2), (-22.5, 11.2), (-22.5, 45.6), (-26.1, 45.1), (-63.9, 12.9)]), 0, 16.5))
    # power house
    box(-78.9, -22.8, -32.6, -5, 11)
    # entrance building at the head of the steps
    box(-41.4, -8, -5, 11.2, 5.5)
    o = [(-78.9, -32.6), (-22.8, -32.6), (-22.8, -36.5), (54.5, -36.5), (54.5, -4.6), (32, -4.6), (32, 13.6), (54.8, 13.6), (54.8, 45.8),
         (-22.5, 45.6), (-26.1, 45.1), (-63.9, 12.9), (-64.2, 11.2), (-41.4, 11.2), (-41.4, -5), (-78.9, -5)]
    return {'o': [s.ring(o)], 'p': p, 'v': 111, 'g': [
        '###.....###',
        '#.#.....#.#',
        '###.###.###',
        '#.#.#.#.#.#',
        '###.###.###',
        '#.#######.#',
        '###.#.#.###']}
