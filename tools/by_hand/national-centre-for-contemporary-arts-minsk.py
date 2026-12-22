"""National Centre for Contemporary Arts, Nekrasova Street 3, Minsk (Iosif Zborovsky; built in the early 1980s as
the Creative Workshops for artists; the centre's own building from 2015 until it closed on 29 October 2026, when the
premises passed to the Belarusian State Academy of Arts).

The record is an organisation with two venues: this building, and the ground floor of the Stalinist apartment block at
Prospekt Nezavisimosti 47 (an eight-storey block of flats, not the centre's own building). Nekrasova 3 is the one
building that was its own, OpenStreetMap names it for the centre (way 25323234, arts_centre, two levels), and the pin
falls about 25 m south-east of it, so this is the building drawn. The file previously matched for the id
(assets/buildings) was the hipped-roof school next door (way 38575956, Yakuba Kolasa 47/2), not the centre.

A long two-storey bar in red brick, about 60 by 16 m, running north-east to Nekrasova Street, with the car park in
front of its north-west facade. From the north-east end: a flat block with the centre's name, a lower link with the
entrance, then two studio volumes whose mono-pitch roofs rise to the north-east and fall to the south-west (the
"triangular projections" of the centre's logo), then a lower flat range, and at the south-west end a wing that turns
out to the north-west under a pitched metal roof, its gable facing the car park.

Sources: OpenStreetMap (the outline, two levels, flat roof); the Russian Wikipedia article on the centre (architect,
date, the roof projections); two Wikimedia Commons photographs of the north-west facade (NCSI.jpg, summer, along the
facade from the car park; Nekrasova,3.jpg, winter, straight on at the entrance); the Esri satellite view (the bar's
depth of about 16 m, the north-east block, the link, and the two lighter studio roofs with glazed bands). Published:
two storeys. Estimated: every height, scaled from the entrance doors in the winter photograph (about 2.3 m): the
name block about 9.6 m, the link 8.2 m, the studio roofs about 10.8 m at the high side and 8.0 m at the low side,
the south-west range 8.4 m, the wing's ridge about 10 m. The lengths along the bar come from the satellite view
(name block 9.3 m, link 5 m, each studio volume about 9.4 m).

Frame: `along` runs north-east along the north-west facade (bearing 33), from the corner where the facade meets the
south-west wing (along 0) to Nekrasova Street (along 59.5); `out` runs south-east (bearing 123), from the facade
(out 0) to the back wall (out 16 to 19). The wing reaches out -14 toward the car park.
"""

ORIGIN = (53.9298581, 27.5962585)    # OSM corner where the facade meets the south-west wing
BEARING = 33
FALL = (BEARING + 180) % 360         # the studio roofs fall to the south-west

# The OpenStreetMap outline of way 25323234, [lon, lat].
OUTLINE = [(27.5959807, 53.9298387), (27.5960308, 53.9298833), (27.5960805, 53.9299275), (27.5962585, 53.9298581),
           (27.5967596, 53.9303039), (27.5969944, 53.9302124), (27.5969156, 53.9301423), (27.5968831, 53.9301549),
           (27.59653, 53.9298382), (27.5964042, 53.9297255), (27.5963264, 53.9297558), (27.596286, 53.9297198)]


def draw(h):
    s = h.site(BEARING, *ORIGIN)
    part = h.part
    p = []

    # The south-west wing, out toward the car park, under a pitched roof whose gables face north-west and south-east.
    p.append(part(s.box(-11.9, 0.0, -14.0, 9.9), 0, 10.0, 2.6, 'gabled'))
    # The lower flat range of the bar, from the wing to the first studio volume.
    p.append(part(s.box(-7.2, 15.7, 0.0, 16.1), 0, 8.4))
    p.append(part(s.box(15.7, 26.5, 0.0, 16.1), 0, 8.4))
    # The two studio volumes: mono-pitch roofs high on the north-east side, falling to the south-west.
    for a0, a1 in ((26.5, 36.0), (36.0, 45.2)):
        p.append([[s.box(a0, a1, 0.0, 16.2)], 0, 10.8, 2.8, 'skillion', FALL, 0])
    # The link with the entrance.
    p.append(part(s.box(45.2, 50.2, 0.0, 16.3), 0, 8.2))
    # The name block at the north-east end, deeper than the rest.
    p.append(part(s.box(50.2, 59.5, 0.0, 19.0), 0, 9.6))

    outline = [[round(x, 6), round(y, 6)] for x, y in OUTLINE]
    outline.append(outline[0])

    # Its mark: the north-west facade, the name block on the left, the two sawtooth studio roofs, the wing's gable.
    mark = ['...#...#...',
            '##.##..##..',
            '##.###.###.',
            '##########.',
            '##########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Looking south-east from the car park at the north-west facade.
    return {'o': [outline], 'p': p, 'v': 123, 'g': mark}
