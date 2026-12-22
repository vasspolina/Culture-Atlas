"""Fries Museum, Wilhelminaplein 92, Leeuwarden (Hubert-Jan Henket of Bierman Henket architecten with Bonnema
Architecten, Hardegarijp; built 2010 to 2012, opened 13 September 2013). The new building was paid for by a bequest
of the architect Abe Bonnema (died 2001), whose will asked for Henket as its architect; Bonnema did not design it.

It stands on the east side of the Wilhelminaplein (the Zaailand). A dark stone-clad box on a recessed glass ground
floor with white columns carries, on a few very tall slender columns, a great flat roof with a wood-coloured soffit
that reaches far out over the square on the west and a little on the south; a strip of skylights runs in the roof
along the west face, over the glazed corner (the "stedelijke vitrine") at the south-west.

Sources: OpenStreetMap (way 917810206, the museum half of the BAG building shared with the Ariane apartments to its
north; the roof is mapped as multipolygon 12452842, outer way 917810205, its inner rings being the skylights);
nl.wikipedia (architect, dates); the museum's 2010 annual report (roof edge about 21 m; glass vitrine at most 11.5 m
high); photographs by Michel Kievits on ArchDaily (west face from the square, the south-west corner, the soffit and
columns). Published: roof edge about 21 m. Estimated from the photographs: the glass ground floor 5.5 m and set back
about 2 m under the box, the box up to the roof at 19.2 m, the roof slab 1.8 m thick, column positions.

Positions are the mapped rings. `along` runs east by south (bearing 97) with the south face; `out` runs square to it,
towards the south (negative out is north). The pin sits on the building.
"""


def draw(h):
    s = h.site(97)
    P = h.part
    # The box as mapped, with its notch at the north-east and the strip that meets the Ariane block on the north.
    box = s.ring([(26.5, -33.6), (26.5, -27.9), (43.3, -27.8), (43.2, 11.8), (-13.1, 11.6), (-13.0, -28.0),
                  (-8.2, -28.0), (-8.2, -33.6)])
    roof = s.box(-27.4, 48.9, -37.8, 15.3)
    parts = [
        # Glass ground floor, set back under the box on the square and the south.
        P(s.ring([(26.5, -33.6), (26.5, -27.9), (43.3, -27.8), (43.2, 9.6), (-11.0, 9.6), (-11.0, -28.0),
                  (-8.2, -28.0), (-8.2, -33.6)]), 0, 5.5),
        # The dark box, up to the underside of the roof.
        P(box, 5.5, 19.2),
        # The great roof, overhanging the square by 14 m.
        P(roof, 19.2, 21.0),
    ]
    # The tall slender columns that hold the overhang over the square and on the south.
    for a, o in [(-21.0, -30.0), (-21.0, -16.0), (-21.0, -2.0), (-21.0, 11.0), (-4.0, 13.5), (16.0, 13.5),
                 (36.0, 13.5)]:
        parts.append(P(s.circle(a, o, 0.45, 10), 0, 19.2))
    return {
        'o': [box],
        'p': parts,
        'v': 97,
        'g': ['###########',
              '###########',
              '.#.#####.#.',
              '.#.#####.#.',
              '.#.##..#.#.',
              '.#.##..#.#.',
              '.#.#.#.#.#.'],
    }
