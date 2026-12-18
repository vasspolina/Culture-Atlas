"""Bundeskunsthalle (Kunst- und Ausstellungshalle der Bundesrepublik Deutschland), Bonn (Gustav Peichl, 1989 to 1992).

A square two-storey block, 96.3 m a side and 12 m high (both published, German Wikipedia), with a roof garden and three
pointed light towers (cones clad in blue ceramic with glazed tips), and in front of its north-east side, on the
Helmut-Kohl-Allee, a row of 16 Corten-steel columns for the 16 Lander. OpenStreetMap outlines the block well (96.7 m a
side, the light well, the slot and the wedge-shaped court with the wavy wall on the Museumsplatz side, all of which the
aerial view shows) and maps the three cones (to 26, 30 and 35 m) and the columns (14 m, each a node). Its block
stood at one height with no towers drawn above the roof, so the outline is kept at 12 m, the cones are stood on the roof
at their mapped places, sizes and heights (their height to width, about 2 to 1, matches the Commons photograph of the
roof garden, "...Bundeskunsthalle-9278.jpg"), and the columns are added at their mapped places, 1.2 m across
(estimated). The open stair that climbs the Museumsplatz front to the roof garden ("...Bundeskunsthalle-9246.jpg") is
drawn as a stepped wedge 3 m wide; its length (13 m) and place, ending at the slot, are estimated from that photograph
and the aerial view. Cone heights and stair are estimates or OSM figures, not published ones.
`along` runs up the Museumsplatz (north-west) front from the west corner to the north corner; `out` runs into the
building, to the south-east; the front is at out = 0.
"""


def draw(h):
    s = h.site(53.31, 50.71427, 7.121059)        # the west corner
    part = h.part
    # The mapped outline (OpenStreetMap), in along/out: the front with its slot, the opening to the wedge-shaped
    # court and the court's stepped wavy wall; and the light well.
    front = [(0, 0), (48.0, -0.5), (48.1, 7.4), (50.1, 7.5), (50.0, 0.2), (75.7, 0.2), (75.7, 8.0), (62.4, 8.6),
             (62.5, 9.4), (63.0, 10.0), (65.5, 10.8), (66.8, 13.7), (69.1, 14.3), (70.3, 17.3), (72.7, 17.9),
             (73.4, 20.1), (74.5, 20.9), (76.3, 21.4), (77.5, 24.3), (79.9, 25.1), (81.0, 27.9), (83.4, 28.5),
             (84.0, 30.6), (85.0, 31.5), (85.7, 31.6), (85.7, 7.7), (79.0, 7.8), (78.9, 0.1), (96.7, 0),
             (97.1, 96.7), (1.1, 97.2)]
    outline = [s.ring(front), s.ring([(23.8, 55.4), (24.0, 74.1), (33.7, 74.0), (33.5, 55.3)])]
    p = [[outline, 0, 12.0, 0, '', None, 0]]
    # The three light towers on the roof garden: (along, out, radius, top).
    for a, o, r, top in ((48.2, 44.2, 4.1, 26.0), (43.1, 59.5, 4.7, 30.0), (64.2, 54.5, 5.9, 35.0)):
        p.append(part(s.circle(a, o, r, 24), 12.0, top, top - 12.0, 'cone'))
    # The open stair up the front to the roof garden, rising south-west to the slot at along 50.
    for i in range(6):
        p.append(part(s.box(50.0, 63.0 - 13.0 / 6 * i, -3.0, 0), 0, 2.0 * (i + 1)))
    # The 16 columns along the Helmut-Kohl-Allee, 14 m high, about 8 m apart (mapped nodes).
    first, last = (50.7141872, 7.1229598), (50.7150507, 7.1219247)
    a0, o0 = s.of([first[1], first[0]])
    a1, o1 = s.of([last[1], last[0]])
    for i in range(16):
        f = i / 15
        p.append(part(s.circle(a0 + (a1 - a0) * f, o0 + (o1 - o0) * f, 0.6, 12), 0, 14.0))
    # Its mark: the low white block with the three pointed towers above it.
    mark = ['..#........',
            '..#....#...',
            '.###...#..#',
            '.###..###.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # From the Museumsplatz, looking south-east at the entrance front and the stair, the towers behind.
    return {'o': outline, 'p': p, 'v': 143, 'g': mark}
