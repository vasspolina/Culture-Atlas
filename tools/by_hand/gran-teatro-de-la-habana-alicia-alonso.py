"""Gran Teatro de La Habana Alicia Alonso, the former Palacio del Centro Gallego, Paseo del Prado between San Rafael and
San Jose, facing Parque Central (Paul Belau with Purdy and Henderson, 1907-1914, opened 1915; built round the hall of
the Teatro Tacon of 1838, whose walls were refaced to match).

Sources: OpenStreetMap relation 19355360 ("Gran Teatro de La Habana"), whose outline is kept as it is, with its parts:
three corner towers (ways 936188237-242, at Prado and San Rafael, Prado and San Jose, San Jose and Consulado), a long
round-ended flat roof behind the Prado front (1414923032), a glazed dome on a drum (1414523318, 1414923030) and a gabled
roof over the old Tacon hall (936188243); Esri aerial imagery, which shows the same shapes (its roofs lean about 8 m east
of the mapped footprint): a red tiled roof with its ridge running east-west in the north-west quarter, the ribbed glass
dome south of it, the raised round-ended roof along Prado, flat roofs with a row of rooflights along San Jose, and no
tower at the plain Consulado and San Rafael corner. Photographs seen, all Wikimedia Commons: "Gran Teatro de La Habana
Alicia Alonso.jpg" (from the corner of Prado and San Jose: the long arcaded San Jose side and the Prado front),
"The Great Theatre of Havana (Gran Teatro de La Habana).jpg" (the Prado front square on: arcaded ground floor under a
balcony, two tall storeys of arched bays, an ornamented parapet with a higher crest at the middle, a tower with a bronze
angel at each end), "Back of original Tacon Theatre. San Rafael and Consulado" (the plain stone corner, no tower) and
the 1916 postcard "Palacio del Centro Gallego".
Published: the architect, the dates, the corner towers and their angel sculptures. Estimated from the photographs and
the mapped tower spacing (56 m between the two Prado towers): the balcony over the arcade at about 11 m, the main cornice
at 24 m and the parapet to 26.5 m, the middle crest to 29.5 m, the rounded corner bays to 27 m, each tower in two drums
to 36.5 m under a cupola to 39.5 m, the angel to about 43 m; the raised roof along Prado 28 m, the glass dome 32 m, the
ridge of the Tacon roof 30 m.
`along` runs south down the Prado front from San Rafael (bearing 170.5) and `out` runs west into the block towards
Consulado, both from the pin, which stands in the Prado roadway about 20 m east of the front (out = 23.8).
"""


def draw(h):
    s = h.site(170.5)
    part = h.part
    k = s.k

    def en(pts):
        """Metres east and north of the pin (as measured off OpenStreetMap) to [lon, lat]."""
        r = [[round(s.lon + e / k, 7), round(s.lat + n / 111320, 7)] for e, n in pts]
        return r + [r[0]]

    p = []
    # The block as OpenStreetMap outlines it, to the main cornice.
    outline = [(-31.7, 25.6), (-29.4, 24.8), (-27.8, 22.8), (-25.5, 8.3), (-23.4, -4.8), (-21.1, -19.7), (-18.6, -34.8),
               (-18.9, -36.5), (-20.0, -37.5), (-87.6, -49.6), (-89.3, -49.2), (-90.5, -48.1), (-96.4, -21.2),
               (-103.2, 12.7), (-59.3, 20.7)]
    o = en(outline)
    p.append(part(o, 0, 24.0))
    # The ornamented parapet round all four fronts, and the higher crest over the middle of the Prado front.
    p.append(part(s.ring([(-28.5, 23.7), (31.5, 24.1), (31.5, 26.3), (-28.5, 25.9)]), 24.0, 26.5))
    p.append(part(s.ring([(-30.5, 27.0), (-29.6, 99.6), (-27.4, 99.5), (-28.3, 27.0)]), 24.0, 26.5))
    p.append(part(s.ring([(33.7, 27.0), (34.4, 94.5), (32.2, 94.5), (31.5, 27.0)]), 24.0, 26.5))
    p.append(part(s.ring([(33.0, 94.0), (-29.6, 97.4), (-29.6, 99.6), (33.0, 96.6)]), 24.0, 26.5))
    p.append(part(s.box(-2.5, 6.5, 23.8, 25.6), 26.5, 29.5, 1.5, 'gabled'))
    # The raised round-ended roof behind the Prado front.
    pill = [(-42.1, 11.2), (-35.5, -25.7), (-35.0, -27.2), (-34.1, -28.4), (-32.8, -29.3), (-31.3, -29.8), (-29.7, -29.7),
            (-28.3, -29.2), (-27.0, -28.2), (-26.2, -26.9), (-25.8, -25.4), (-25.8, -23.8), (-32.4, 13.1), (-33.0, 14.6),
            (-34.1, 15.9), (-35.6, 16.7), (-37.3, 17.0), (-39.0, 16.7), (-40.4, 15.8), (-41.5, 14.5), (-42.1, 12.9)]
    p.append(part(en(pill), 24.0, 28.0))
    # The glass dome on its drum, over the middle of the block.
    p.append(part(s.circle(6.1, 55.7, 9.0), 24.0, 27.0))
    p.append(part(s.circle(6.1, 55.7, 6.6), 27.0, 32.0, 4.5, 'dome'))
    # The red tiled roof over the old Tacon hall, its ridge running east-west.
    p.append(part(s.box(-28.0, 4.5, 58.0, 96.5), 24.0, 30.0, 6.0, 'gabled'))
    # The three corner towers: a rounded corner bay, two drums, the cupola and the angel.
    for a, b in ((-25.9, 28.7), (29.7, 27.8), (30.1, 92.6)):
        p.append(part(s.circle(a, b, 4.8, 24), 0, 27.0))
        p.append(part(s.circle(a, b, 3.0, 16), 27.0, 33.0))
        p.append(part(s.circle(a, b, 2.2, 16), 33.0, 36.5))
        p.append(part(s.circle(a, b, 2.2, 16), 36.5, 39.5, 3.0, 'dome'))
        p.append(part(s.circle(a, b, 0.5, 8), 39.5, 43.0))
    # Its mark: the Prado front, arcade and arched bays under the parapet's crest, an angel tower at each end.
    mark = ['.#.......#.',
            '###.....###',
            '.#...#...#.',
            '###.###.###',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the corner of Prado and San Jose, as in the photographs: the Prado front and the long arcaded side.
    return {'o': [o], 'p': p, 'v': 290, 'g': mark}
