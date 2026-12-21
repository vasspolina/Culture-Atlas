"""Bangkok Kunsthalle, 599 Soi Phantha Chit, Pom Prap, Bangkok: the former Thai Wattana Panich printing house.

A post-war concrete printing works and warehouse, built in stages as the publisher's headquarters (the oldest part said
to be some seventy years old), gutted on its upper floors by a fire in 2001 and empty until Khao Yai Art opened it as
the Kunsthalle in 2024. Published: three connected buildings of different ages and floor heights, about 6,600 to
8,000 m2 in all (ArchDaily, Tatler Asia, Wikipedia), on the corner of Maitri Chit Road. Sources: six photographs on
Wikimedia Commons, "Bangkok Kunsthalle - exterior (2026) - img 01" to "img 06" (the north facade on Soi Phantha Chit,
taken looking west-southwest from beside the shophouse at its east end, with door 599 two bays in); Esri World Imagery
seen from above; OpenStreetMap (the gallery node 13955697790 at the pin, and building way 1182436133, which runs on
past the Kunsthalle to Krung Kasem Road and also takes in the shophouses to the east, which are not drawn).

Drawn: the six-storey block on the soi (a tall ground floor under a band of concrete vent blocks, five floors of brick
panels and glass block behind thin concrete fins), from the shophouse at its east end to about the middle of the
frontage; and the lower block west of it that fills the corner on Maitri Chit Road, seen beyond the tall one in the
photographs, its roof ruined in the aerial view. The long low strip of sheds behind it along Maitri Chit Road (ways
1182436132, 1182436103) is not drawn: nothing shows that it belongs to the Kunsthalle. Estimated: the tall block 22 m
(about 5 m for the ground floor and 3.4 m a floor above, counted in the photographs), the corner block 17 m, the
split between the two blocks (from the roofs in the aerial view and the door's place in the photographs), and a low
rooflight over the light well the sources describe. The footprint is OpenStreetMap's north, south and west edges,
cut off at the east end of the tall block. The frame is set at the pin with `along` running east and `out` running
south; the helper below takes (east, north) pairs, in metres.
"""


def draw(h):
    s = h.site(90)
    part = h.part

    def ring(pts):            # (east, north) pairs
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return ring([(e0, n0), (e1, n0), (e1, n1), (e0, n1)])

    corner = [(-16.5, -17.2), (6.0, -19.6), (6.0, 7.0), (-12.5, 9.8), (-23.9, 12.1), (-25.7, 12.0),
              (-28.0, 9.3), (-27.9, 6.4)]
    tall = [(6.0, -19.6), (18.6, -21.0), (31.0, -21.1), (31.0, 3.9), (19.9, 4.7), (6.0, 7.0)]
    p = []
    # The lower block on the corner of Maitri Chit Road.
    p.append(part(ring(corner), 0, 17.0))
    # The six-storey block on Soi Phantha Chit, with door 599 near its east end.
    p.append(part(ring(tall), 0, 22.0))
    # A low rooflight over the light well.
    p.append(part(box(10, 28, -8, -3), 22.0, 23.6, 1.6, 'gabled'))
    o = [ring(tall[:-1] + [(6.0, 7.0), (-12.5, 9.8), (-23.9, 12.1), (-25.7, 12.0), (-28.0, 9.3), (-27.9, 6.4),
                             (-16.5, -17.2)])]
    mark = ['######.....',
            '#.#.##.....',
            '###########',
            '#.#.##.#.#.',
            '###########',
            '#.#.##.#.#.',
            '###########',
            '#.#.##.#.#.',
            '###########',
            '#.....##.#.',
            '###########']
    # From the soi, as in the photographs: the camera looks south-southwest at the north facade.
    return {'o': o, 'p': p, 'v': 200, 'g': mark}
