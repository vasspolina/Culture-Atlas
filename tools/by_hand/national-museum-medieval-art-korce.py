"""National Museum of Medieval Art, Korçë, Albania (new facades DEA Studio, interior Bolles + Wilson, opened 2016).

A dark plastered block with rough stone panels, built round an unfinished concrete frame (ArchDaily 800159, Divisare).
Seen: Roman Mensing's photograph of the south front square on (ArchDaily) and the building from above (Esri World
Imagery). Measured: the footprint, 34.8 x 16.3 m, is OpenStreetMap's (way 681092970); the places along the front and the
heights are scaled off the photograph from that length, so they are good to about half a metre. Estimated: the depth of
the porch, the wooden recesses and the ramp. The north side was seen only from above and is left plain.
`along` runs east with the front from its west corner, `out` runs south from the front line towards the park.
"""


def draw(h):
    s = h.site(92.4, 40.612286, 20.786499)
    part = h.part
    d = -16.3
    p = [
        part(s.box(0, 8, d, 0), 0, 10.9),               # west block
        part(s.box(8, 20.9, d, -2.6), 0, 10.9),         # the body behind porch and entrance
        part(s.box(20.9, 22.3, d, -1.4), 0, 10.6),      # wooden joint between the two halves
        part(s.box(22.3, 34.8, d, 0), 0, 11.2),         # east block
        part(s.box(21.6, 26.6, 0, 1.2), 0, 5.3),        # low wall with the museum's name
        part(s.box(8, 13.1, -2.6, 0), 4.9, 8.0),        # the lower half of the overhanging floor
        part(s.box(13.1, 20.9, -2.6, 0.5), 4.9, 11.3),  # the overhanging box above the door
        part(s.box(8, 14.3, -0.5, 0), 0, 1.7),          # stone base of the porch, either side of the ramp
        part(s.box(17.3, 20.9, -0.5, 0), 0, 1.7),
        part(s.box(8, 20.9, -2.6, -0.5), 0, 1.6),       # its floor
    ]
    for a in (9.9, 13.4, 16.7, 20.2):                   # its four stone piers
        p.append(part(s.box(a - 0.4, a + 0.4, -0.7, 0), 1.6, 4.9))
    for i in range(4):                                  # the ramp down to the park
        p.append(part(s.box(14.3, 17.3, i * 2.0 - (0.5 if i == 0 else 0), (i + 1) * 2.0), 0, 1.6 - i * 0.4))
    mark = ['#####.#####',
            '#####.#####',
            '##.##.##.##',
            '#####.#####',
            '###########',
            '##.#.#.####',
            '##.#.#.##.#',
            '##.###.####']
    return {'o': [s.box(0, 34.8, d, 0)], 'p': p, 'v': 2, 'g': mark}
