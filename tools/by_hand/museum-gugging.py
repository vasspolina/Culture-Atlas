"""museum gugging, Maria Gugging: the former children's ward of the hospital, a long white three-storey house on a hillside.

Two square blocks, each round a small glazed light well, joined by a range with a pediment; two wings run back from them on
the uphill side and hold the entrance court, which has a glass porch along its inner side.
Measured, from Austria's open 1 m laser surface model (BEV, ALS), counted from 268.3 m above the sea, the ground at the foot
of the long front: eaves 14, ridges 15.9, pediment 17.2, glass porch 7.4, glass over the wells 13.4. Plan: OpenStreetMap;
the lines of the ridges from Austria's open aerial (basemap.at).
The court lies about 3 m above the foot of the long front, so on that side the real walls are that much lower.
Seen in photographs: the entrance court, the long front and south end, the north-east corner. The house was built in 1896
(museumgugging.at). Estimated: the size of the light wells and the slope of the porch roof.
Left out: roof hatches, vents, the painted star, and the Villa and the pavilions beside it.
`along` runs north-north-east with the long front; `out` east-south-east, downhill.
"""


def draw(h):
    s = h.site(23, 48.31317778, 16.25829972)
    p = []
    out = [(36.8, -13.5), (36.8, 11.7), (18.4, 11.8), (18.4, 9.8), (10.8, 9.8), (10.8, 11.8), (-7.3, 11.9), (-7.2, 10.2), (-14.5, 10.2),
           (-14.5, 11.8), (-32.7, 11.8), (-32.8, -14), (-15.8, -14), (-15.8, -19.8), (-5.5, -19.9), (-5.5, -1.2), (9.2, -1.2),
           (9.4, -19.6), (19.9, -19.9), (19.9, -13.4)]
    wells = [(-21.2, -15.8, -6.8, -.9), (19.8, 25.3, -6.9, -.9)]
    walls = h.part(s.ring(out), 0, 14)
    walls[0] += [s.box(*w) for w in wells]
    p.append(walls)
    for w in wells:
        p.append(h.part(s.box(*w), 0, 13.4, 1.4, 'pyramidal'))

    def roof(a0, a1, o0, o1, top=15.9, shape='hipped'):
        p.append(h.part(s.box(a0, a1, o0, o1), 14, top, top - 14, shape))

    # Low hipped roofs, one over each range; they run into each other as on the house.
    roof(-32.7, 36.8, -.9, 11.7)
    roof(-32.7, -21.2, -13.9, 11.7)
    roof(25.3, 36.8, -13.4, 11.7)
    roof(-15.8, -5.5, -19.8, 9)
    roof(9.3, 19.8, -19.7, 9)
    roof(-32.7, -8, -13.9, -6.8, 15.4)
    roof(12, 36.8, -13.4, -6.9, 15.4)
    # The pediment in the middle of the long front.
    p.append(h.part(s.box(-7.3, 10.8, 3, 11.8), 14, 17.2, 3.2, 'gabled'))
    p[-1][5] = 23     # falls along the front: the gable faces downhill
    # The glass porch in the court.
    q = h.part(s.box(-5.5, 9.2, -7.2, -1.2), 0, 7.4, 1.1, 'skillion')
    q[5] = 293
    p.append(q)

    o = [s.ring([c for c in out if c not in ((-5.5, -1.2), (9.2, -1.2))][:15] + [(-5.3, -7.2), (9.2, -7.2)] + out[-3:])]
    # Its mark: the long front with the pediment and three rows of windows.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    # From below the south-east corner, along the front with the pediment.
    return {'o': o, 'p': p, 'v': 325, 'g': mark}
