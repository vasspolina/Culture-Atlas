"""Yamaguchi Center for Arts and Media (YCAM), Nakazono-cho 7-7, Yamaguchi (Arata Isozaki, built August 2001 to April
2003, opened 1 November 2003). The record is the arts centre; by the organisation rule it is drawn as the building it
occupies, which it shares with the Yamaguchi City Central Library: one long two-storey hall under a single wave roof,
the functions (theatre Studio A, gallery Studio B, cinema, library) set side by side along its length.

Sources: the English Wikipedia article (the building 170 m long, 50 m wide and 20 m tall, two floors; the wave roof
after the ridgelines of the mountains around), the Japanese article (2 storeys above ground, Galvalume roofing), and
the Wikimedia Commons photograph "YCAM.jpg" (from Yamaguchi Central Park to the northwest, looking southeast at the
long northwest front, the NHK mast to its left): a glazed hall whose roof rises in three waves from the northeast end,
each crest higher, the highest a little past the middle, then a long gently falling stretch to a rounded edge at the
southwest end, where a lower glazed block stands. The footprint is OpenStreetMap's (way 239844964, 172 by 42 m). The
20 m height is published; the other crest and trough heights, their places along the hall and the low southwest block
are estimated from the one photograph, so the wave positions may be off by a few metres.

`along` runs northeast along the park front from the building's west corner (bearing 49.6); `out` runs southeast,
across the building, 0 to 42.
"""


def draw(h):
    s = h.site(49.6, 34.169202, 131.4663984)
    part = h.part
    L, W = 171.5, 42.4
    # The roof's height along the hall, as (metres from the northeast end, height), from the photograph.
    prof = [(0, 10.5), (4, 12.6), (14, 14.0), (28, 11.4), (44, 16.5), (62, 13.2), (90, 20.0), (110, 19.0),
            (135, 17.6), (152, 16.6), (156, 15.4), (158, 13.5)]

    def height(d):
        for (d0, z0), (d1, z1) in zip(prof, prof[1:]):
            if d0 <= d <= d1:
                return z0 + (z1 - z0) * (d - d0) / (d1 - d0)
        return prof[-1][1]

    p = []
    # The wave roof: the hall cut into bands across its width, each as tall as the roof over its middle.
    edges = [0, 2, 4, 7, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50, 54, 58, 62, 67, 72, 77, 82, 86, 90, 94,
             100, 106, 112, 120, 128, 136, 144, 150, 154, 156, 158]
    for d0, d1 in zip(edges, edges[1:]):
        z = round(height((d0 + d1) / 2), 1)
        p.append(part(s.box(L - d1, L - d0, 0, W), 0, z))
    # The lower glazed block at the southwest end.
    p.append(part(s.box(0, L - 158, 0, W), 0, 11.0))
    o = s.box(0, L, 0, W)
    # Its mark: the three rising waves and the long roof, as seen from the park (northeast end on the left).
    mark = ['......#....',
            '.....####..',
            '...#.#####.',
            '.#.#######.',
            '##########.',
            '###########',
            '###########',
            '###########',
            '###########']
    # Seen from Central Park, as in the photograph: the camera looks southeast at the long northwest front.
    return {'o': [o], 'p': p, 'v': 135, 'g': mark}
