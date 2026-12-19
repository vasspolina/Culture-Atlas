"""PAV - Parco Arte Vivente, via Giordano Bruno 31, Turin: the exhibition building of the park (conceived by Piero
Gilardi; architecture Gianluca Cosmacini with Alessandro Fassi; opened 1 November 2008).

A semi-underground building on a former industrial site: timber-roofed halls under a planted earth roof, round an open
octagonal court (where Gilles Clement's Jardin Mandala grows), entered from the north down a sunken paved plaza between
gabion walls, through a tall glazed gable. The pin is the address point 31a on that plaza, about 60 m north of the
building; the drawing stands where the building is.

Sources: OpenStreetMap relation 1681502 (PAV Parco Arte Vivente, building=museum), an outer ring and the octagonal
court as its inner ring, taken here as the outline; Esri World Imagery at zoom 19, which shows the court (its south
half in shadow, so open and sunk), the gabled roof of the entrance hall running north from the court to the plaza,
and planting over the rest; Wikimedia Commons photographs "Torino - Parco Arte Vivente - Centro sperimentale d'arte
contemporanea - 2024-09-30 10-31-53 001.jpg" and "002.jpg" (the glazed gable in the sunken plaza, from the north) and
"Parco d'Arte Vivente - Torino 04-2012 - panoramio.jpg" (the grassed mound of the roof, from the park to the south).

Published: nothing in figures; the plan is the mapped outline. Estimated from the photographs: the plaza sunk about
2.5 m below the park; the glazed gable about 8.5 m above the plaza floor, so its ridge 6.2 m and eaves 3.8 m above the
park; the earth roof in two tiers, 2.2 m at its edge and 3.6 m round the court. Heights are from the park ground.
The hall is 7.4 m wide (from the imagery). Points are in metres east and north of the pin.
"""


def draw(h):
    s = h.site(0)                      # bearing 0: along = north, out = east

    def P(e, n):
        return s.at(n, e)

    def ring(pts):
        r = [P(e, n) for e, n in pts]
        return r + [r[0]]

    part = h.part
    # The court, as OpenStreetMap maps it (the relation's inner ring), clockwise from its north-west corner.
    court = [(5.6, -67.0), (10.6, -66.8), (16.8, -72.7), (16.9, -77.3), (10.9, -83.3), (6.4, -83.6), (0.1, -77.8), (-0.1, -73.0)]
    cx, cy = sum(p[0] for p in court) / 8, sum(p[1] for p in court) / 8

    def grow(f):
        return [(cx + (e - cx) * f, cy + (n - cy) * f) for e, n in court]

    p = []
    # The earth roof: two tiers of eight pieces round the court, the outer tier reaching the mapped edge.
    for f, base, top in ((2.15, 0, 2.2), (1.6, 2.2, 3.6)):
        out = grow(f)
        for i in range(8):
            j = (i + 1) % 8
            p.append(part(ring([court[i], court[j], out[j], out[i]]), base, top))
    # The north end of the mapped outline, where the halls run up to the sunken plaza.
    p.append(part(ring([(3.6, -52.0), (10.1, -48.6), (13.8, -48.4), (21.6, -56.1), (25.4, -61.3), (20.0, -63.0), (2.0, -61.0)]), 0, 2.2))
    # The small glazed box on the roof to the north-east (seen in the imagery).
    p.append(part(ring([(20.0, -58.5), (24.0, -59.5), (23.5, -63.5), (19.5, -63.0)]), 0, 3.0))
    # The entrance hall: a gabled timber hall, its glazed gable on the plaza, its ridge running south to the court.
    p.append(part(ring([(4.7, -51.0), (12.1, -51.0), (12.1, -67.0), (4.7, -67.0)]), 0, 6.2, 2.4, 'gabled'))
    # The outline: the relation's outer ring and the court.
    outer = [(10.1, -48.6), (13.8, -48.4), (21.6, -56.1), (18.7, -58.9), (20.3, -60.6), (22.3, -58.6), (25.4, -61.3),
             (26.4, -81.5), (15.0, -93.5), (1.3, -93.8), (-9.2, -81.9), (-9.8, -66.6), (3.6, -52.0), (5.8, -52.0),
             (6.0, -58.0), (7.9, -58.0), (10.1, -57.9)]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '...#.#.#...',
            '##.#####.##',
            '###.#.#.###',
            '###########']
    # The glazed gable faces north down the plaza: the camera looks south.
    return {'o': [ring(outer), ring(court)], 'p': p, 'v': 180, 'g': mark}
