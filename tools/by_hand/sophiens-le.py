"""Sophiensæle, Sophienstraße 18, Berlin-Mitte: the hall building (Saalbau) of the former Handwerkervereinshaus
(Joseph Fraenkel and Theodor Kampffmeyer, 1904-05; the independent theatre there since 1996, renovated 2011).

The theatre uses three rooms of the hall building (the Festsaal, the Hochzeitssaal and the Kantine); the building is
the Handwerkerverein's own house, built for its halls, and the theatre is now its main user, so the whole hall building
is drawn. The 1852 front house on Sophienstraße, with the terracotta double portal, is a separate residential building
on the same lot and is not drawn. Sources: OpenStreetMap's footprint of the hall building (way 23991957, five levels;
the theatre node sits inside it), the German Wikipedia article on the Handwerkervereinshaus (five wings in an H plan
between Sophienstraße and Gipsstraße, brick with clinker facing, round-arched windows, the main hall on the first
floor across the crossbar), and the photographs on Wikimedia Commons "FassadeSophiensaele.jpg" and
"Handwerkervereinshaus anno 1999 Sophienstraße.png" (the courtyard face of the crossbar: a ground floor, the tall hall
storey with big arched windows, two upper storeys, a sloping roof with dormers behind the parapet over the western
part, and over the eastern three bays a raised attic storey under its own roof), and the 2026 view through the gate.
Published: the plan (from the mapped outline) and five storeys. Estimated from the photographs by storey count: the
eaves at 19 m, the crossbar's roof to 23 m, the raised eastern block to 23 m with its roof to 26 m, the side wings at
18.5 m with flat tops (their roofs are not in the photographs). The raised block's depth (9 m) is a guess.
`along` runs east-southeast along the courtyard face of the crossbar, from its western corner; `out` runs south-
southwest from that face towards Sophienstraße (negative out is north, towards Gipsstraße).
"""


def draw(h):
    # The crossbar's courtyard face, western corner; the face runs at a bearing of 121, the wings at 31.
    s = h.site(121, 52.525915, 13.4014509)
    part = h.part
    wing, eave = 18.5, 19.0
    p = []
    # The western wing: its southern leg into the first courtyard, its middle, its northern leg towards Gipsstraße.
    p.append(part(s.ring([(-5.9, 6.5), (-0.2, 6.7), (0, 0), (-6.0, -2.4)]), 0, wing))
    p.append(part(s.box(-6.0, 0, -21.8, 0), 0, wing))
    p.append(part(s.ring([(-6.0, -21.8), (1.9, -21.8), (1.9, -31.8), (2.7, -31.8), (2.5, -35.8), (-5.8, -35.7)]), 0, wing))
    # The eastern wing, the same three pieces.
    p.append(part(s.ring([(21.4, 0.1), (21.7, 8.9), (25.7, 9.0), (26.0, 2.3)]), 0, wing))
    p.append(part(s.ring([(21.4, 0.1), (26.0, 2.3), (27.4, -21.5), (20.9, -21.5)]), 0, wing))
    p.append(part(s.ring([(20.9, -21.5), (27.4, -21.5), (27.5, -38.7), (21.3, -38.2), (18.7, -38.0), (18.8, -34.7),
                          (20.6, -34.6)]), 0, wing))
    # The crossbar: the halls, the Festsaal on the first floor, under a roof with dormers.
    p.append(part(s.box(0, 21.4, -21.8, 0), 0, 23.0, 4.0, 'hipped'))
    # Over the eastern three bays of the courtyard face: the raised attic block under its own roof.
    p.append(part(s.box(13.0, 21.4, -9.0, 0), 0, 26.0, 3.0, 'hipped'))
    outline = [(1.9, -21.8), (20.9, -21.5), (20.6, -34.6), (18.8, -34.7), (18.7, -38.0), (21.3, -38.2), (27.5, -38.7),
               (27.4, -37.5), (26.0, 2.3), (25.7, 9.0), (21.7, 8.9), (21.4, 0.1), (0, 0), (-0.2, 6.7), (-5.9, 6.5),
               (-6.0, -2.4), (-6.0, -13.2), (-6.1, -24.2), (-5.9, -29.7), (-5.8, -35.7), (2.5, -35.8), (2.7, -31.8),
               (1.9, -31.8)]
    # Its mark: the courtyard face, the raised block on the right, the arched hall windows and the portal.
    mark = ['.......####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '##.#...#.##',
            '##.#...#.##',
            '###########',
            '#.##...##.#',
            '####...####']
    # Seen from the courtyard, as in the photographs: the camera looks north-northeast at the crossbar's face.
    return {'o': [s.ring(outline)], 'p': p, 'v': 31, 'g': mark}
