"""Indian Caribbean Museum of Trinidad and Tobago, Waterloo Road, Carapichaima (opened 2006).

From photographs with the museum's name on the tower (National Trust of Trinidad and Tobago, buzz.tt,
cityseeker.com): a low single-storey hall behind a pink street front, the front stepping up in two parapets
to a square entrance tower on paired columns, one window in the wall to each side. No outline is mapped in
OpenStreetMap; the plan is placed on the roof the Esri aerial view (zoom 19) shows at the pin, 12 m wide on
the north side of Waterloo Road and 21 m deep under one ridge, with paving before its middle. Heights are
read from the photographs against the 2.2 m door: the side walls and the canopy about 3.4 m, the parapets
about 4.3 and 5.1 m, the tower about 7 m with its cap; none is published.
`along` runs east with the street front, `out` runs south towards Waterloo Road.
"""


def draw(h):
    s = h.site(90, 10.47995, -61.45858)
    part = h.part
    p = []
    # The hall behind, one ridge running back from the street.
    p.append(part(s.box(-8.2, 3.8, -16.0, 4.6), 0, 5.0, 1.6, 'gabled'))
    # The street front: the wall, and two parapets stepping up towards the tower.
    p.append(part(s.box(-8.2, 3.8, 4.6, 5.8), 0, 3.6))
    p.append(part(s.box(-6.8, 2.4, 4.6, 5.6), 3.6, 4.3))
    p.append(part(s.box(-5.4, 1.0, 4.6, 5.4), 4.3, 5.1))
    # The entrance tower, open below on four columns, and its cap.
    for a in (-4.1, -0.8):
        p.append(part(s.box(a, a + 0.5, 6.6, 7.1), 0, 3.0))
    p.append(part(s.box(-4.1, -0.3, 4.6, 7.1), 3.0, 6.3))
    p.append(part(s.box(-4.4, 0.0, 4.4, 7.4), 6.3, 6.6))
    p.append(part(s.box(-3.9, -0.5, 4.8, 6.9), 6.6, 7.1))
    p.append(part(s.box(-4.1, -0.3, 4.6, 5.8), 0, 3.0))
    mark = ['...#####...',
            '...#####...',
            '..#######..',
            '.####.####.',
            '####...####',
            '#.##...##.#',
            '####...####']
    o = s.ring([(-8.2, -16.0), (3.8, -16.0), (3.8, 5.8), (0.0, 5.8), (0.0, 7.4), (-4.4, 7.4), (-4.4, 5.8), (-8.2, 5.8)])
    # Seen from Waterloo Road: the camera looks north.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
