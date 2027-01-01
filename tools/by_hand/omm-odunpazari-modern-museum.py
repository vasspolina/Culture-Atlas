"""OMM Odunpazarı Modern Museum, Atatürk Bulvarı 37, Eskişehir (Kengo Kuma and Associates, opened 2019).

From photographs and drawings of the museum published with the architects' name (Metalocus, ArchDaily,
Architizer, Alamy): a cluster of boxes of stacked timber beams, each turned a little against the next, low
towards the steps that climb from the boulevard on the north and rising to the
boxes round the central skylight. The plan is the outline OpenStreetMap maps as "Modern Sanat Müzesi", cut
here into five boxes after the roofs in the Esri aerial view (zoom 18) and the architects' axonometric
drawing. Heights are measured on the architects' north elevation against its 10 m scale bar (Metalocus):
the terrace box by the steps about 5.5 m, the next boxes about 11 and 15 m, the top about 17.5 m above the
boulevard side; which box takes which height follows the axonometric drawing. The ground is drawn level
though the site climbs about 4 m to the south.
`along` runs east, `out` runs south, away from the boulevard.
"""


def draw(h):
    s = h.site(90, 39.764722222, 30.5225)
    part = h.part
    p = []
    # The low box by the boulevard steps, its roof a terrace.
    p.append(part(s.ring([(-9.9, -37.7), (3.0, -40.7), (5.2, -31.0), (-7.9, -28.1)]), 0, 5.5))
    # The box on the north-east.
    p.append(part(s.ring([(9.1, -38.2), (22.1, -28.9), (16.2, -18.5), (3.2, -27.8)]), 0, 11))
    # The box behind the terrace.
    p.append(part(s.ring([(-12.7, -27.2), (5.2, -31.0), (8.0, -20.0), (-9.7, -17.0)]), 0, 15))
    # The top box, with the skylight over the atrium.
    p.append(part(s.ring([(-6.5, -22.0), (13.5, -19.0), (13.3, 1.2), (4.4, 1.9), (-8.0, -2.0)]), 0, 17.5))
    # The lower box on the south-west.
    p.append(part(s.ring([(-4.6, 12.5), (-20.0, 2.1), (-11.0, -11.2), (4.4, -0.8)]), 0, 9))
    mark = ['....####...',
            '....####...',
            '..######.##',
            '..#########',
            '###########',
            '###########',
            '###.....###']
    o = s.ring([(22.1, -28.9), (10.9, -9.1), (13.3, 1.2), (4.4, 1.9), (-4.6, 12.5), (-20.0, 2.1), (-14.8, -6.1),
                (-16.8, -8.1), (-9.7, -18.2), (-12.7, -27.2), (-7.9, -28.1), (-9.9, -37.7), (3.0, -40.7),
                (6.3, -34.0), (9.1, -38.2)])
    # Seen from the boulevard steps: the camera looks south.
    return {'o': [o], 'p': p, 'v': 180, 'g': mark}
