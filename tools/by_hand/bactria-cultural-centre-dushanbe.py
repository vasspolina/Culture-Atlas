"""Bactria Cultural Centre, Dushanbe, in the 3Zero House: a pale green house with white quoins and window frames in the
lane behind Mirzo Tursunzoda Street, two storeys under a green hipped roof, with a three-storey entrance bay and a deep
canopy on slim posts facing its court to the south-east.

Sources: the Esri satellite views (plan and roofs; the house is not in OpenStreetMap), a photograph of the entrance from
the court (3zero.org) and two of the east corner, one with the sign Centre Culturel Bactria, one with 3Zero House. They fit
this house: green hipped roof with an arched dormer on the court side and another on the north-east end, the taller bay
seven metres from the corner, the car park in front and the new tower blocks behind. No plan or published height was found.
Measured from the satellite view, allowing for its slant: the plan. Counted in storeys in the photographs: eaves
7.6 m (two), bay 10.4 m (three) with its gable to 11.2 m; the ridge, 11.2 m, is an estimate. The far ends and the north-west side are known only from above. The
small pavilion at the south-west corner of the court is not in the photograph and is left out.
`along` runs north-east with the front, `out` runs south-east into the court, both from the house's east corner.
"""


def draw(h):
    s = h.site(59, 38.57142 - 2.6 / 111320, 68.79578 + 12.0 / 87040)
    p = [
        h.part(s.box(-18.0, 0, -12.2, 0), 0, 11.2, 3.6, 'hipped'),              # house, north-east part
        h.part(s.box(-25.3, -17.6, -12.5, 0.6), 0, 10.6, 3.0, 'hipped'),        # house, south-west part
        h.part(s.box(-12.2, -7.2, -5.0, 1.6), 0, 10.7, 0.3, 'hipped'),          # three-storey entrance bay
        h.part(s.box(-11.8, -8.6, -2.0, 1.9), 10.2, 11.2, 0.9, 'gabled'),       # its gable
        h.part(s.box(-12.4, -8.2, 1.6, 4.4), 4.1, 4.6),                         # canopy
        h.part(s.box(-12.2, -12.0, 4.0, 4.2), 0, 4.1),                          # its posts
        h.part(s.box(-8.6, -8.4, 4.0, 4.2), 0, 4.1),
        h.part(s.box(-11.4, -8.8, 1.6, 2.9), 0, 0.9),                           # steps
        h.part(s.box(-11.8, -8.5, 2.9, 3.4), 0, 0.6),
        h.part(s.box(-12.1, -8.2, 3.4, 3.9), 0, 0.3),
        h.part(s.box(-15.4, -13.9, -2.6, -0.4), 7.6, 9.6, 0.6, 'round'),        # arched dormers
        h.part(s.box(-5.6, -3.6, -3.6, -0.3), 7.6, 9.7, 1.0, 'round'),
        h.part(s.box(-3.6, -0.3, -7.4, -5.4), 7.6, 9.7, 1.0, 'round'),
    ]
    o = s.ring([(0, 0), (0, -12.2), (-18.0, -12.2), (-18.0, -12.5), (-25.3, -12.5), (-25.3, 0.6), (-17.6, 0.6), (-17.6, 0),
                (-12.2, 0), (-12.2, 1.6), (-7.2, 1.6), (-7.2, 0)])
    return {'o': [o], 'p': p, 'v': 310, 'g': [
        '....###....',
        '...#####...',
        '...#.#.#...',
        '.#######.#.',
        '###########',
        '#.##.#.#.##',
        '#########.#',
        '#.#.....#.#',
        '#.#.###.#.#',
        '###.###.###',
    ]}
