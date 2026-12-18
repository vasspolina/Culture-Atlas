"""Leopold Museum, MuseumsQuartier, Vienna (Laurids and Manfred Ortner, Ortner & Ortner, 1997 to 2001; MQ Libelle on
the roof by the same architects, 2020, light circles by Brigitte Kowanz).

A white shell-limestone block in the Haupthof, published as 40 by 46 m in plan and 24 m high (German Wikipedia; the
architects' project page), reached by a ten-metre stair. OpenStreetMap's outline (way 20411606, named Leopold Museum,
height 24 m) is right in size and place and is kept; the pin stands on it. Its two rooftop parts mark the MQ Libelle,
the pavilion on the south-west half of the roof (its boomerang plan agrees with the architects' 2014 site plan); they
are kept in plan but lowered to the published height of the pavilion, a little over 4 m, here 4.5 m, with the mapped
smaller ring as a low raised roof on it (estimate). From photographs (Wikimedia Commons: the court front from the
Haupthof, 2009 to 2024; the museum's own photograph of the roof): the glass balustrade round the roof (about 1.2 m,
estimated), two of the three steel light circles on posts over the court front (about 12 m across, 4 m above the roof,
estimated; the third is only glimpsed and is left out), the stair rising along the court front towards the south-west
to an entrance terrace about 4.2 m up, and the dark glazed walkway at the south-west end of the front, about 7 to 10.5 m
up (both estimated from the photographs; the stair's place matches OpenStreetMap's steps).
`along` runs along the court front (north-west face, 46 m) from the west corner north-east to the north corner; `out`
runs square to it, south-east into the building; negative `out` is the court.
"""
import math

# What OpenStreetMap maps (copied here, since the build overwrites assets/buildings/leopold-museum.json):
# the outline (way 20411606) and the two parts of the MQ Libelle (ways 1080832641, 1279708118).
OUTLINE = [[[16.359015, 48.202318], [16.358652, 48.202588], [16.359119, 48.202861], [16.359481, 48.202591], [16.35914, 48.202395], [16.359015, 48.202318]]]
LIBELLE = [[16.358797, 48.202509], [16.358937, 48.202429], [16.358932, 48.202393], [16.35894, 48.202378], [16.358954, 48.202367], [16.358971, 48.202356], [16.359028, 48.20235], [16.359054, 48.202356], [16.359067, 48.20237], [16.359082, 48.202399], [16.359239, 48.202461], [16.359256, 48.202478], [16.359261, 48.202503], [16.359251, 48.202525], [16.359231, 48.202541], [16.359197, 48.202549], [16.35916, 48.202548], [16.359088, 48.202523], [16.358935, 48.202609], [16.358892, 48.202618], [16.358852, 48.202616], [16.358816, 48.202603], [16.358793, 48.202582], [16.358782, 48.202561], [16.358782, 48.202533], [16.358797, 48.202509]]
LIBELLE_TOP = [[16.358861, 48.202519], [16.358864, 48.202533], [16.358875, 48.202547], [16.358893, 48.202554], [16.358909, 48.202556], [16.358926, 48.202553], [16.359057, 48.202482], [16.359079, 48.202477], [16.359101, 48.202478], [16.359141, 48.202489], [16.359157, 48.202488], [16.359171, 48.202482], [16.359174, 48.202464], [16.35916, 48.202454], [16.35906, 48.202421], [16.359048, 48.202414], [16.359027, 48.202377], [16.359017, 48.202372], [16.359002, 48.202372], [16.35899, 48.202378], [16.358993, 48.202412], [16.358981, 48.202433], [16.358876, 48.202499], [16.358864, 48.202509], [16.358861, 48.202519]]


def draw(h):
    W = [16.358652, 48.202588]          # west corner of the mapped outline
    s = h.site(48.75, W[1], W[0])
    part = h.part
    outline = OUTLINE
    p = [[outline, 0, 24.0, 0, '', None, 0]]
    # The glass balustrade round the roof edge.
    for a0, a1, o0, o1 in ((0, 46.1, 0, 0.3), (0, 46.1, 40.0, 40.3), (0, 0.3, 0, 40.3), (45.8, 46.1, 0, 40.3)):
        p.append(part(s.box(a0, a1, o0, o1), 24.0, 25.2))
    # MQ Libelle: the mapped pavilion plan at its published height, and its raised roof.
    p.append([[LIBELLE], 24.0, 28.5, 0, '', None, 0])
    p.append([[LIBELLE_TOP], 28.5, 29.2, 0, '', None, 0])
    # Kowanz's light circles: a steel ring on posts, over the court front.
    for a, o in ((44.0, 5.0), (25.0, 2.0)):
        p.append(part(s.arc(a, o, 5.6, 6.1, 0, 360, 36), 28.0, 28.4))
        for deg in (60, 180, 300):
            pa, po = a + 5.85 * math.cos(math.radians(deg)), o + 5.85 * math.sin(math.radians(deg))
            p.append(part(s.box(pa - 0.15, pa + 0.15, po - 0.15, po + 0.15), 24.0, 28.0))
    # The stair, rising south-west along the front to the entrance terrace.
    steps = 6
    for i in range(steps):
        a1 = 39.0 - i * 10.0 / steps
        p.append(part(s.box(a1 - 10.0 / steps, a1, -5.5, 0), 0, round(4.2 * (i + 1) / steps, 2)))
    # The entrance terrace, a stone block in front of the court front.
    p.append(part(s.box(17.0, 29.0, -7.0, 0), 0, 4.2))
    # The glazed walkway from the terrace towards the old Hofstallungen wing to the south-west.
    p.append(part(s.box(4.0, 20.0, -7.5, -0.5), 7.0, 10.5))
    # Its mark: the white block with two light circles on the roof and the stair up its front.
    mark = ['.###...###.',
            '#.#.#.#.#.#',
            '.###...###.',
            '###########',
            '#.........#',
            '#...##....#',
            '#.........#',
            '#.........#',
            '#....##...#',
            '#...####..#',
            '###########']
    # Seen from the Haupthof, looking south-east at the court front.
    return {'o': outline, 'p': p, 'v': 139, 'g': mark}
