"""New York Philharmonic: David Geffen Hall, 10 Lincoln Center Plaza (Max Abramovitz, opened 1962 as Philharmonic Hall;
Avery Fisher Hall 1973 to 2015; rebuilt inside by Diamond Schmitt and Tod Williams Billie Tsien, reopened 2022).

The orchestra's home, the hall on the north side of Josie Robertson Plaza, named "David Geffen Hall" in OpenStreetMap
(way 265354527, the outline used here). From two photographs (M. Sullivan's Bluffton University pages: the plaza front
and the plaza-and-Columbus corner) and the published descriptions: a glass box set inside a loggia of tall tapered
travertine columns, 44 in all, under a deep flat cornice, with a slab band at the first floor showing between the
columns; the plaza front has ten columns (nine bays), the long sides fourteen. The footprint (79.2 by 59.4 m) and the
heights are OpenStreetMap's: the cornice at 24.0 m, a raised roof over the auditorium at 27.4 m (its rounded outline is
mapped and kept as it is). Estimated from the photographs: the cornice depth (1.6 m), the column size (1.5 by 1.2 m),
the glass set back 2.5 m (4.5 m on the ground floor) and the band at 5.8 to 6.6 m. The 2022 rebuilding kept the shell.
`along` runs up the long side, Manhattan north (bearing 29), from the plaza front (along = 0) to 65th Street (79.2);
`out` runs east, from the west side (out = 0) to the Columbus Avenue side (59.4).
"""


def draw(h):
    s = h.site(29, 40.772639, -73.983552)
    part = h.part
    L, W = 79.2, 59.4
    cornice = 22.4
    p = []
    # The glass box: the ground floor set deeper under the loggia, the floors above nearer the columns.
    p.append(part(s.box(4.5, L - 4.5, 4.5, W - 4.5), 0, 5.8))
    p.append(part(s.box(2.5, L - 2.5, 2.5, W - 2.5), 5.8, cornice))
    # The first-floor band, seen between the columns.
    p.append(part(s.box(0.6, L - 0.6, 0.6, W - 0.6), 5.8, 6.6))
    # The colonnade: ten columns across each short side, fourteen along each long side (44 in all).
    cw, cd = 1.5, 1.2
    cols = set()
    for i in range(10):
        o = i * W / 9
        cols.add((0.0, round(o, 2)))
        cols.add((L, round(o, 2)))
    for i in range(14):
        a = i * L / 13
        cols.add((round(a, 2), 0.0))
        cols.add((round(a, 2), W))
    for a, o in sorted(cols):
        a0 = min(max(a - cw / 2, 0), L - cw) if o in (0.0, W) and a not in (0.0, L) else (0 if a == 0 else L - cd)
        a1 = a0 + (cw if o in (0.0, W) and a not in (0.0, L) else cd)
        o0 = min(max(o - cw / 2, 0), W - cw) if a in (0.0, L) else (0 if o == 0 else W - cd)
        o1 = o0 + (cw if a in (0.0, L) else cd)
        p.append(part(s.box(a0, a1, o0, o1), 0, cornice))
    # The cornice: one deep flat slab over the whole footprint.
    p.append(part(s.box(0, L, 0, W), cornice, 24.0))
    # The auditorium's raised roof, as OpenStreetMap maps it (rounded towards the plaza).
    hall = [(19.6, 46.4), (18.8, 39.1), (18.4, 29.8), (18.8, 20.7), (20.1, 12.5), (27.5, 10.6), (42.0, 9.0), (57.7, 9.9),
            (73.2, 11.6), (73.2, 47.5), (58.9, 49.2), (44.6, 49.9), (29.5, 48.6)]
    p.append(part(s.ring(hall), 24.0, 27.4))
    o = [[-73.982934, 40.772383], [-73.983552, 40.772639], [-73.983097, 40.773261], [-73.982481, 40.773002],
         [-73.982934, 40.772383]]
    # The mark: the plaza front, the cornice over the colonnade and the band at the first floor.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the plaza: the camera looks Manhattan north at the ten-column front.
    return {'o': [o], 'p': p, 'v': 29, 'g': mark}
