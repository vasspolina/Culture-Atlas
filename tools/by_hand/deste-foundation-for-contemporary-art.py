"""DESTE Foundation for Contemporary Art, Filellinon 11 & Emmanouil Pappa, Nea Ionia, Athens.

The record is an organisation, a private foundation set up in 1983 by Dakis Joannou. It stands here for its Athens
space, the building it occupies alone and has used as its main venue since 2006. Its earlier home from 1998, the
former paper factory in Neo Psychiko (Christian Hubert), is not this building. The Nea Ionia building went up in 1931
as a sock factory (en.wikipedia; one source says cement factory) and was converted by Christos Papoulias in 2006,
keeping the old structure. OpenStreetMap way 721706039 carries the name, the address and the museum tags, and the
record's pin falls inside it.

Sources: the OpenStreetMap outline (used as it is), the Esri World Imagery aerial, and two photographs on the My Art
Guides page for DESTE. One shows the street front: a tall blank white wall with the big grey "Monument to Now" crate
drawn on it, a long low slot of windows, a street wall in front, and at its right end a narrower white tower with
balconies, the round DESTE sign and a brick-capped top. The other shows the red entrance stair in the side court. The
aerial shows a coffered skylight roof over the street hall, red tiled hipped roofs on an L of older wings behind it,
two flat blocks on the west side and a small open-beamed court between them.
Published: the dates, the architect, the footprint. Estimated from the photograph (the tower counted at four levels)
and the aerial: hall 12.5 m, tower 14 m plus a 1 m brick cap, tiled wings 7 m to the eaves and 10 m to the ridge,
west blocks 8 m and 6 m, the open court 4 m. The rear wings were seen only from above.

Frame: origin at the mapped south-west corner on Emmanouil Pappa; `along` runs east-north-east with the street front
(bearing 72), `out` runs south-south-east, so the building lies at negative `out`.
"""


def draw(h):
    s = h.site(72, 38.039742, 23.759971)
    P = h.part
    o = s.ring([(0.0, 0.0), (25.3, 0.0), (25.2, 1.2), (26.5, 1.1), (26.3, 5.5), (30.8, 5.8), (30.9, -3.5),
                (31.2, -32.2), (20.1, -33.8), (2.4, -29.6), (3.4, -14.8), (7.1, -14.9), (7.1, -10.7), (-1.0, -10.6)])
    parts = [
        # the street hall under its coffered skylight roof, the "Monument to Now" wall facing the street
        P(s.ring([(0.0, 0.0), (25.3, 0.0), (25.3, -12.0), (13.0, -12.0), (13.0, -10.7), (-1.0, -10.6)]), 0, 12.5),
        # the white tower at the east end of the front, balconies and DESTE sign, brick cap on top
        P(s.box(25.3, 30.9, -11.0, 1.1), 0, 14),
        P(s.box(25.8, 30.4, -10.5, 0.6), 14, 15),
        # the gate bay on the street
        P(s.ring([(25.2, 1.1), (26.5, 1.1), (26.3, 5.5), (30.8, 5.8), (30.9, 1.1)]), 0, 3),
        # the older wings behind, tiled hipped roofs: a north-south wing and an east-west wing
        P(s.box(13.0, 21.0, -29.0, -12.0), 0, 10, 3, 'hipped'),
        P(s.ring([(21.0, -28.0), (31.1, -29.0), (31.0, -20.0), (21.0, -20.0)]), 0, 10, 3, 'hipped'),
        # the small open-beamed court between them
        P(s.box(21.0, 30.9, -20.0, -11.0), 0, 4),
        # the flat blocks on the west side
        P(s.ring([(2.4, -29.6), (13.0, -31.5), (13.0, -15.0), (3.4, -14.8)]), 0, 8),
        P(s.ring([(3.4, -14.8), (13.0, -15.0), (13.0, -12.0), (7.1, -10.7), (7.1, -14.9)]), 0, 6),
        # the north tip of the outline behind the tiled wings
        P(s.ring([(13.0, -31.5), (20.1, -33.8), (31.2, -32.2), (31.1, -29.0), (13.0, -29.0)]), 0, 6),
    ]
    # the street front: blank wall with the crate drawing, slot window, tower at the right
    g = ['.........##',
         '#########.#',
         '#..####.#.#',
         '#.#....##.#',
         '#.####.#..#',
         '#.#..#.#..#',
         '#.#..#.#..#',
         '#..####...#',
         '#.........#',
         '#.#######.#',
         '###########']
    # the front faces south-south-east onto Emmanouil Pappa: the camera looks north-north-west
    return {'o': [o], 'p': parts, 'v': 342, 'g': g}
