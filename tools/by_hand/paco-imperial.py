"""Paco Imperial, Praca XV de Novembro, Rio de Janeiro: the former governors' and royal palace, begun in 1738: white ranges
of two and three storeys under tiled roofs round three courts, with a taller three-bay block in the middle of the front
to the bay.

The outline, courts and the steps in height are OpenStreetMap's, and satellite imagery (0.12 m a pixel) lies exactly on them and
gives the ridges. OpenStreetMap's heights (8.1, 12.0 and 15.1 m) are all about 2.5 m short of what a head-on
photograph of the front shows when scaled by the 12.1 m middle block: eaves at 10.6 m beside it and 17.6 m on it. The
same 2.5 m was added to the middle section (14.5 m). An aerial photograph from the west confirms the order of the
heights. Roof pitches and the height of the metal roof over the closed court are estimates.

along runs north-east towards the bay; out runs south-east, towards Palacio Tiradentes.
"""


def draw(h):
    s = h.site(53.1)
    part = h.part
    LOW, MID, TOP = 10.6, 14.5, 17.6

    def roof(a0, a1, o0, o1, eave, rise, shape='hipped', base=0):
        ridge = 53.1 if (a1 - a0) >= (o1 - o0) else 143.1
        return [[s.box(a0, a1, o0, o1)], base, eave + rise, rise, shape, (ridge + 90) % 180, 0]

    p = [
        # The two-storey west end: two ridges either side of a slit of a court.
        roof(-51.9, -42.5, -24.0, 9.1, LOW, 2.6),
        roof(-40.9, -31.2, -24.0, 9.1, LOW, 2.6),
        part(s.box(-42.6, -40.8, -24.0, -14.0), 0, LOW + 0.9),
        part(s.box(-42.6, -40.8, -0.2, 9.1), 0, LOW + 0.9),
        part(s.box(-31.3, -28.9, -24.0, -14.0), 0, LOW + 0.6),
        # The three-storey middle: long sides, and two ranges across.
        roof(-33.2, 25.0, -0.2, 9.1, MID, 2.4),
        roof(-13.8, 25.0, -6.8, 9.1, MID, 2.9),
        roof(-29.0, 18.5, -24.0, -14.0, MID, 2.4),
        roof(-13.8, -7.0, -24.0, 6.0, MID, 2.2),
        roof(5.0, 14.8, -24.0, 6.0, MID, 2.4),
        # The closed court and the metal roof raised over it.
        part(s.box(-7.0, 5.0, -16.2, -6.5), 0, 13.0),
        part(s.box(-4.6, 2.8, -15.0, -7.7), 13.0, 16.0),
        part(s.box(-5.4, 3.6, -15.8, -6.9), 16.0, 17.9, 1.9, 'pyramidal'),
        # The front: two storeys either side.
        roof(17.5, 39.0, -24.0, -13.2, LOW, 2.6),
        roof(24.5, 39.0, -1.1, 9.1, LOW, 2.5),
        part(s.box(14.8, 22.7, -14.2, -11.3), 0, LOW),
        # The tall middle block, its eaves standing out, and the scrolls at its shoulders.
        part(s.box(22.7, 39.0, -13.2, -1.1), 0, 17.2),
        part(s.box(22.1, 39.6, -13.8, -0.5), 17.2, 20.1, 2.5, 'hipped'),
    ]
    for d, a, b in ((-1, -13.2, -15.4), (1, -1.1, 1.1)):
        p.append(part(s.box(38.1, 39.05, min(a, b), max(a, b)), 0, 12.0))
        p.append(part(s.box(38.1, 39.05, min(a, a + d), max(a, a + d)), 12.0, 14.0))
    # The balcony across the middle block and the porch at the door.
    p.append(part(s.box(39.0, 39.8, -12.0, -2.3), 13.0, 13.9))
    p.append(part(s.box(39.0, 40.0, -8.8, -5.5), 0, 5.6))
    outline = [s.ring([(39.0, -24.0), (39.0, 9.1), (-51.9, 9.1), (-51.9, -24.0)])]
    # The three-bay block over the long two-storey front.
    mark = ['..#######..',
            '...#####...',
            '...#.#.#...',
            '...#####...',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.###.###.#']
    return {'o': outline, 'p': p, 'v': 215, 'g': mark}
