"""La Friche la Belle de Mai, 41 rue Jobin, Marseille: the old Seita tobacco works' Magasins, La Tour and the Panorama
(warehouses and tower of the Manufacture des tabacs; converted for Marseille-Provence 2013 by ARM Architecture, Matthieu
Poitevin and Pascal Reynaud).

The building the record stands for is the one OpenStreetMap tags as the arts centre (way 68949586, wikidata Q3087629):
Les Magasins, a long, low concrete warehouse whose roof is the Friche's public terrace, with La Tour at its south-east
end and the Panorama gallery standing on the roof. Sources: ARM's drawings published on Divisare (roof plan 2012,
long and cross sections, massing axonometric), Esri satellite imagery, the Commons photographs "Friche Belle de Mai.JPG"
(La Tour from the street, rubblestone, six rows of windows) and "Marseille Friche la Belle de Mai Toit terrasse.jpg"
(the terrace from above). Published: terrace 7,500 to 8,000 m2; La Tour R+5; Panorama about 400 to 475 m2, about
12 m above the ground, cantilevered over the cour Jobin. Measured from the roof plan's scale bar (and checked against
the satellite picture): the Magasins 122 m long, La Tour 23.6 by 44.4 m, the Panorama 30.8 by 14.9 m, the roof slots
of the light wells. Estimated from the sections: the terrace at 14 m, La Tour's roof at 20.5 m, the Panorama's top at
23 m. The mapped outline is right for the Magasins' width (76.5 m, used here; the plan reads 71.5, so the plan's
cross-wise positions are stretched to fit) but stops at 128 m: it leaves out the outer two thirds of La Tour, which
reaches 144.6 m. The record's pin (41 rue Jobin) sits on the small Studio building at the entrance, about 130 m
north-east of the Magasins; Triangle-Asterides' pin falls inside the Magasins.

`along` runs south-east down the long side, from the Magasins' north corner on the street; `out` runs south-west
across it, from the side that faces the Cartonnerie (out = 0) to the street side (out = 76.5).
"""


def draw(h):
    s = h.site(142.5, 43.3111618, 5.3899296)
    part = h.part
    p = []
    W = 76.5                      # the Magasins' width, out
    L = 122.0                     # their length, along
    # Les Magasins: a full ground storey, then the two upper storeys cut by the long light wells under the terrace.
    p.append(part(s.box(0, L, 0, W), 0, 4.5))
    full = [(0, 34.4), (42.0, 90.0), (97.6, 104.6), (111.4, L)]
    for a0, a1 in full:
        p.append(part(s.box(a0, a1, 0, W), 4.5, 14.0))
    # The wells: two slots each in the rows at 34 m and 90 m, two shorter ones at 105 m; a 1 m rim on the street side.
    for a0, a1, cuts in ((34.4, 42.0, (10.1, 46.4, 53.5, 75.5)), (90.0, 97.6, (10.1, 46.4, 53.5, 75.5)),
                         (104.6, 111.4, (23.0, 46.4, 54.2, 75.5))):
        c1, c2, c3, c4 = cuts
        for o0, o1 in ((0, c1), (c2, c3), (c4, W)):
            p.append(part(s.box(a0, a1, o0, o1), 4.5, 14.0))
    # La Tour: the rubblestone block of six storeys at the south-east end, on the street side.
    p.append(part(s.box(120.6, 144.6, 31.2, 78.5), 0, 20.5))
    # The Panorama: a white box on the terrace beside the Cartonnerie, its end held out over the cour Jobin.
    p.append(part(s.box(97.4, 128.2, 7.1, 23.0), 14.0, 23.0))
    # The stair house where the terrace meets La Tour's fourth floor.
    p.append(part(s.box(114.0, 120.6, 25.0, 31.2), 14.0, 17.0))
    # The ground it covers: the Magasins with La Tour standing out at the end.
    o = s.ring([(0, 0), (L, 0), (L, 31.2), (144.6, 31.2), (144.6, 78.5), (120.6, 78.5), (120.6, W), (0, W)])
    # Its mark: from the cour Jobin, La Tour's window grid on the left, the Panorama raised over the long terrace block.
    mark = ['......#####',
            '#####.#...#',
            '#.#.#.#...#',
            '#####.#####',
            '#.#.#.#####',
            '#####.#...#',
            '#.#.#.#####',
            '#####.#...#',
            '###########']
    # The camera looks north-west at La Tour's end wall and the Panorama's cantilever.
    return {'o': [o], 'p': p, 'v': 305, 'g': mark}
